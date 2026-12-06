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

Bu modül hiçbir şey kaydetmez: diske, grafiğe ya da günlüğe yazmaz. Not içeriği günlüğe hiç yazılmaz.
"""

from __future__ import annotations

import json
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

    # NP-TODO(arda): tests/register/test_preview.py "assert llm.calls == 1" iki adımda tutmaz (2 çağrı).
    # NP-TODO(emine): tests/e2e/test_e2e.py "assert llm.calls == 1" için de aynısı (04 bölüm 8 isteği, PR'da).
    first = _ask(client, build_course_prompt(text, vocabulary), COURSE_PROMPT)
    course = first.get("course")
    if not isinstance(course, str) or not vocabulary.is_course(course):
        # Ders yoksa konu da önerilmez: konu her zaman bir derse bağlıdır (02#4). Tahmin uydurma.
        return TagSuggestion(course=None, topics=[], summary=_summary(first))

    second = _ask(client, build_topic_prompt(text, vocabulary, course), TOPIC_PROMPT)
    return TagSuggestion(course=course, topics=_topics(second, vocabulary, course), summary=_summary(first))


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
