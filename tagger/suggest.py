# NOTEPROOF-FILE
# module:   tagger
# owner:    aleyna          second: eylem
# story:    S3
# contract: 02#5.3
# depends:  ontology.vocab.Vocabulary
# status:   wip
"""Etiket önerisi: notun metninden, sözlükteki bir ders, konular ve iki cümlelik özet önerir.

Proposal'daki aktivite modelinde adım 4a; story S3: "Transaction fee notu yüklenince AI, SEN0401 dersini
ve sözlükten 'Transaction fees' konusunu önerir; yazar onaylayana kadar hiçbir şey kaydedilmez."

Akış:
1. İstemler her çağrıda Vocabulary'den üretilir (elle yazılmış konu listesi yok). Böylece Eylem sözlüğe
   konu eklediğinde tagger kendiliğinden onu da görür.
2. Modele iki adımda sorulur (ALY-6, istem v2). 1. adım dersi seçer ve özeti yazar:
   {"course": ..., "summary": ...}. 2. adım yalnızca o dersin konularını görür: {"topics": [...]}.
3. Yanıtlar kodla süzülür: sözlükte olmayan ders ya da konu kimliği çıktıya giremez (02#5.3). Modelin
   "uydurduğu" bir kimlik, kayıt servisinde SHACL ihlaline (S4) dönüşmeden burada düşer. En çok
   MAX_TOPICS konu kalır.
4. Boş ya da okunamayan yanıt bir kez yeniden sorulur. Yine okunamazsa hata değil, boş öneridir: yazar
   dersi ve konuları listeden kendisi seçer.

5. Uzun not kısaltılır (ALY-7): modele en çok MAX_NOTE_CHARS karakter gider, notun başı ve sonu.
6. Aynı metin aynı istemciye yeniden gelirse modele sorulmaz, önceki öneri döner (ALY-7). Önbellek yalnızca
   bellektedir ve süreç kapanınca biter; anahtarı metnin kendisi değil SHA-256 özetidir.

Bu modül hiçbir şey kaydetmez: diske, grafiğe ya da günlüğe yazmaz. Not içeriği günlüğe hiç yazılmaz.
"""

from __future__ import annotations

import hashlib
import json
import threading
import weakref
from collections import OrderedDict
from dataclasses import dataclass
from typing import TYPE_CHECKING

from .llm import LLMClient, client_from_env

if TYPE_CHECKING:
    # Yalnızca tip denetimi için: suggest sözlüğü parametre olarak alır, tagger çalışırken rdflib'i
    # içe aktarmak zorunda kalmaz. Testler gerçek sözlüğü (ontology.vocab, EYL-3) kullanır.
    from ontology.vocab import Vocabulary


# NP-CONTRACT(02#5.3): alan adları ve türleri sabit; kayıt servisi (Arda) önizleme yanıtına bunları koyar.
@dataclass(frozen=True)
class TagSuggestion:
    course: str | None  # "Course_SEN0401" ya da None
    topics: list[str]  # yalnızca sözlükteki "Topic_*" kimlikleri; boş olabilir
    summary: str  # iki cümle, notun dilinde


# Bir nota en çok bu kadar konu önerilir. İstem v0 not başına ortalama 3 konu öneriyordu ve bunların çoğu
# notta yalnızca adı geçen konulardı (ALY-6, docs/analysis/aleyna-prompt-v1.md). Model sınırı aşarsa ilk
# önerdikleri kalır; istem modelden konuları önem sırasıyla ister.
MAX_TOPICS = 2

# Modele giden not metninin sınırı (ALY-7). Daha uzun notta baştan HEAD_CHARS, sondan kalan kadar karakter
# gider; ortası atılır. Sebep: ücretsiz planda dakikada 8.000 token var ve not iki adımda iki kez gönderilir.
# Değerlendirme setindeki en uzun not 2.279 karakter; sınır onun iki katından fazla, o notlar kısalmaz.
MAX_NOTE_CHARS = 6000
HEAD_CHARS = 4000
CUT_MARK = "\n[...]\n"

# Bir istemci için bellekte tutulan öneri sayısı (ALY-7). Dolunca en eski öneri atılır.
CACHE_SIZE = 128

# İstem v2 (ALY-6): iki adım. v0 ve v1 sonuçları: docs/analysis/aleyna-prompt-v0.md, aleyna-prompt-v1.md.
# 1. adım yalnızca dersi seçer ve özeti yazar; 2. adım yalnızca o dersin konularını görür. Böylece model
# 98 konuluk sözlüğün tamamını değil, bir dersin konularını okur: istem kısalır, başka dersin konusu karışmaz.
COURSE_PROMPT = (
    "Sen öğrencilerin ders notlarını etiketleyen bir yardımcısın. Notu oku ve aşağıdaki listeden notun "
    "dersini seç.\n"
    "Kurallar:\n"
    "1. Yalnızca listede yazan ders kimliklerini kullan; yeni kimlik uydurma.\n"
    "2. Her dersin altında o dersin ana konu başlıkları yazar; dersi seçerken onlara bak.\n"
    "3. Not bu derslerden hiçbirine uymuyorsa course için null döndür.\n"
    "4. Notu iki cümleyle, notun yazıldığı dilde özetle.\n"
    "Yanıtın yalnızca şu biçimde tek bir JSON nesnesi olsun: "
    '{"course": "...", "summary": "..."}'
)

TOPIC_PROMPT = (
    "Sen öğrencilerin ders notlarını etiketleyen bir yardımcısın. Notun dersi belli. Notu oku ve aşağıdaki "
    "sözlükten notun konusunu seç.\n"
    "Kurallar:\n"
    "1. Yalnızca sözlükte yazan konu kimliklerini kullan; yeni kimlik uydurma.\n"
    "2. Notun ANA konusunu seç: notun tamamını kapsayan en dar konu. Not tek bir alt konuyu anlatıyorsa "
    "o alt konuyu, aynı üst konunun birkaç alt konusunu birlikte anlatıyorsa üst konuyu seç.\n"
    "3. Notta yalnızca adı geçen, örnek olarak ya da kısaca değinilen konuları ekleme. İkinci bir konuyu "
    "yalnızca not onu da en az ana konu kadar ayrıntılı anlatıyorsa ekle. En fazla iki konu; önce ana konu.\n"
    "4. Hiçbir konu uymuyorsa topics için boş liste döndür.\n"
    "Yanıtın yalnızca şu biçimde tek bir JSON nesnesi olsun: "
    '{"topics": ["..."]}'
)


def build_course_prompt(text: str, vocabulary: Vocabulary) -> str:
    """1. adımın istemi: dersler (kimlik ve iki dilde etiket), her dersin ana konu başlıkları ve not."""
    lines = ["DERSLER", "(kimlik | Türkçe etiket | İngilizce etiket; altında ana konu başlıkları)"]
    for course in vocabulary.courses():
        lines.append(f"- {course.id} | {course.label_tr} | {course.label_en}")
        heads = [t for t in vocabulary.topics(course.id) if t.broader == course.id]
        if heads:
            lines.append("    " + "; ".join(f"{t.label_tr} / {t.label_en}" for t in heads))
    lines += ["", "NOT", text.strip()]
    return "\n".join(lines)


def build_topic_prompt(text: str, vocabulary: Vocabulary, course: str) -> str:
    """2. adımın istemi: yalnızca seçilen dersin konuları (kimlik, iki dilde etiket, üst kavram) ve not."""
    chosen = vocabulary.get(course)
    lines = [
        f"DERS: {chosen.id} | {chosen.label_tr} | {chosen.label_en}",
        "SÖZLÜK",
        "Bu dersin konuları (kimlik | Türkçe etiket | İngilizce etiket | üst kavram):",
    ]
    for topic in vocabulary.topics(course):
        lines.append(f"- {topic.id} | {topic.label_tr} | {topic.label_en} | {topic.broader}")
    lines += ["", "NOT", text.strip()]
    return "\n".join(lines)


# NP-CONTRACT(02#5.3): imza sabit. Hiçbir şey kaydetmez; sözlükte olmayan kimliği asla döndürmez.
def suggest(text: str, vocabulary: Vocabulary, llm: LLMClient | None = None) -> TagSuggestion:
    """Notun metni için ders, konu ve özet önerisi döndürür.

    llm verilmezse istemci ortam değişkenlerinden kurulur (client_from_env). Testler her zaman FakeLLM verir.
    """
    if not text or not text.strip():
        # NP-TODO(arda): metni çıkmayan dosyada önizleme bu hatayı yakalayıp yazara "metin okunamadı" demeli.
        raise ValueError("Not metni boş; öneri üretilemez.")
    if not vocabulary.courses():
        raise ValueError("Sözlükte hiç ders yok; öneri üretilemez.")

    client = llm if llm is not None else client_from_env()
    text = shorten(text)
    cache = _cache_for(client)
    key = _cache_key(text, vocabulary)
    if cache is not None:
        with _CACHE_LOCK:
            hit = cache.get(key)
            if hit is not None:
                cache.move_to_end(key)
        if hit is not None:
            return TagSuggestion(course=hit.course, topics=list(hit.topics), summary=hit.summary)

    first = _ask(client, build_course_prompt(text, vocabulary), COURSE_PROMPT)
    course = first.get("course")
    if not isinstance(course, str) or not vocabulary.is_course(course):
        # Ders yoksa konu da önerilmez: konu her zaman bir derse bağlıdır (02#4). Tahmin uydurma.
        return TagSuggestion(course=None, topics=[], summary=_summary(first))

    second = _ask(client, build_topic_prompt(text, vocabulary, course), TOPIC_PROMPT)
    result = TagSuggestion(course=course, topics=_topics(second, vocabulary, course), summary=_summary(first))
    if cache is not None and result.topics:
        # Yalnızca tam öneri saklanır. Dersi ya da konusu çıkmayan yanıt saklanmaz: aynı not yeniden
        # yüklenince modele bir kez daha sorulur, boş yanıt kalıcı olmaz.
        with _CACHE_LOCK:
            cache[key] = TagSuggestion(course=result.course, topics=list(result.topics), summary=result.summary)
            while len(cache) > CACHE_SIZE:
                cache.popitem(last=False)
    return result


def shorten(text: str) -> str:
    """Modele gidecek metin: MAX_NOTE_CHARS'tan uzunsa notun başı ve sonu, arada CUT_MARK."""
    text = text.strip()
    if len(text) <= MAX_NOTE_CHARS:
        return text
    tail = MAX_NOTE_CHARS - HEAD_CHARS
    return text[:HEAD_CHARS].rstrip() + CUT_MARK + text[-tail:].lstrip()


# İstemci başına bir önbellek. İstemci silinince önbelleği de silinir (zayıf başvuru); testlerde her FakeLLM
# kendi boş önbelleğiyle başlar. llm verilmeden çağrıda (client_from_env) her çağrı yeni istemci kurar,
# yani önbellek devreye girmez: önizleme ve ölçüm istemciyi bir kez kurup verir.
_CACHES: weakref.WeakKeyDictionary = weakref.WeakKeyDictionary()
_CACHE_LOCK = threading.Lock()  # önizleme istekleri farklı iş parçacıklarında çalışır (FastAPI)


def _cache_for(client: LLMClient) -> OrderedDict | None:
    try:
        with _CACHE_LOCK:
            return _CACHES.setdefault(client, OrderedDict())
    except TypeError:  # zayıf başvuru ya da hash desteklemeyen istemci: önbelleksiz çalışır
        return None


def _cache_key(text: str, vocabulary: Vocabulary) -> str:
    """Metnin, sözlüğün ve istemlerin SHA-256 özeti. Sözlük ya da istem değişirse eski öneri kullanılmaz."""
    digest = hashlib.sha256()
    for part in (COURSE_PROMPT, TOPIC_PROMPT, str(MAX_TOPICS)):
        digest.update(part.encode("utf-8") + b"\x1e")
    for course in vocabulary.courses():
        for concept in (course, *vocabulary.topics(course.id)):
            line = f"{concept.id}|{concept.label_tr}|{concept.label_en}|{concept.broader}"
            digest.update(line.encode("utf-8") + b"\x1f")
    digest.update(b"\x1e" + text.encode("utf-8"))
    return digest.hexdigest()


def _ask(client: LLMClient, prompt: str, system: str) -> dict:
    """Modele sorar; yanıt boş ya da okunamaz gelirse bir kez daha sorar.

    gpt-oss arada bir boş içerik döndürüyor (akıl yürütme token sınırı tüketiyor); v1 ölçümünde konu
    önerilmeyen notlardan en az biri böyleydi. İkinci yanıt da okunamazsa boş sözlük döner (hata değil).
    """
    data = _parse(client.complete(prompt, system=system))
    if not data:
        data = _parse(client.complete(prompt, system=system))
    return data


def _parse(answer: str) -> dict:
    """Model yanıtındaki JSON nesnesini çıkarır; bulamazsa boş sözlük döner (hata değil)."""
    if not isinstance(answer, str):
        return {}
    # Modeller JSON'u bazen ```json ... ``` bloğuna ya da açıklama cümlelerinin arasına koyar:
    # ilk "{" ile son "}" arasını almak ikisini de kapsar.
    start, end = answer.find("{"), answer.rfind("}")
    if start == -1 or end <= start:
        return {}
    try:
        data = json.loads(answer[start : end + 1])
    except json.JSONDecodeError:
        return {}
    return data if isinstance(data, dict) else {}


def _topics(data: dict, vocabulary: Vocabulary, course: str) -> list[str]:
    """Yanıttaki konuları sözlüğe göre süzer: dersin konusu olmayan kimlik düşer; en çok MAX_TOPICS kalır."""
    allowed = {t.id for t in vocabulary.topics(course)}
    raw_topics = data.get("topics")
    topics: list[str] = []
    for topic in raw_topics if isinstance(raw_topics, list) else []:
        if isinstance(topic, str) and topic in allowed and topic not in topics:
            topics.append(topic)
    return topics[:MAX_TOPICS]


def _summary(data: dict) -> str:
    summary = data.get("summary")
    return summary.strip() if isinstance(summary, str) else ""
