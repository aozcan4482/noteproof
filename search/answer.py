# NOTEPROOF-FILE
# module:   search
# owner:    erdener         second: aysu
# story:    S5
# contract: 02#5.6 answer_from_cards, 02#7 GET /api/search/answer, 02#8 NOTEPROOF_SEARCH_ANSWERS
# depends:  search.service.NoteCard, tagger.llm.LLMClient, ontology.vocab.Vocabulary
# status:   wip
"""Arama yanıtı (D7'nin ikinci yarısı, ERD-8): aramanın bulduğu notlardan kısa bir yanıt, her cümle nota atıflı.

Yanıt yalnızca grafikten gelen bilgiyle yazılır:
1. Modele yalnızca aramanın döndürdüğü not kartlarının başlığı, konuları ve özeti verilir; her not bir numarayla
   ([1], [2] ...) tanıtılır.
2. Model JSON döndürür: her cümle ve dayandığı not numaraları.
3. Yanıt kodla süzülür: atıfsız cümle, aramada olmayan bir nota atıf yapan cümle ve atıf yaptığı notlarla ortak
   anlamlı sözcüğü olmayan cümle atılır. Geriye cümle kalmazsa yanıt yoktur.

Özellik NOTEPROOF_SEARCH_ANSWERS ile açılır; kapalıyken, dil modeli yoksa ya da hata verirse yanıt yoktur ve
arama bundan etkilenmez. Model hatası kullanıcıya hata olarak dönmez, yalnızca günlüğe yazılır.
"""

from __future__ import annotations

import json
import logging
import os
import re
import unicodedata
from collections import OrderedDict
from dataclasses import dataclass
from threading import Lock

from ontology.vocab import Vocabulary
from tagger.llm import LLMClient

from .service import NoteCard

log = logging.getLogger(__name__)

# NP-CONTRACT(02#8): yanıt özelliğinin anahtarı. "1", "true", "on" ya da "yes" ise açık; başka her değer kapalı.
ENV_SEARCH_ANSWERS = "NOTEPROOF_SEARCH_ANSWERS"

MAX_NOTES = 8            # modele verilen en çok not (en yeniler); istem kısa kalsın
MAX_SENTENCES = 4        # yanıttaki en çok cümle
MAX_SENTENCE_CHARS = 300
MIN_SHARED_WORDS = 2     # cümlenin atıf yaptığı notlarla paylaşması gereken anlamlı sözcük sayısı
CACHE_SIZE = 128         # aynı arama aynı notlarla tekrar edilirse dil modeline yeniden gidilmez (kota)

SYSTEM = (
    "Sen bir ders notu arşivinin arama yardımcısısın. Yalnızca sana verilen notlardaki bilgiyi kullanırsın; "
    "notlarda olmayan hiçbir bilgi eklemezsin. Türkçe yazarsın."
)

PROMPT = """Bir öğrenci arşivde şunu aradı: {query}

Arama şu notları buldu:
{notes}

Bu notlara dayanarak aramaya 2-{max_sentences} cümlelik kısa bir yanıt yaz. Kurallar:
- Her cümle yalnızca verilen notlardaki bilgiyi içersin; dışarıdan bilgi ekleme.
- Her cümlenin dayandığı notların numaralarını "notes" alanına yaz.
- Notlar soruya yanıt vermiyorsa boş liste döndür.

Yalnızca şu biçimde JSON döndür, başka hiçbir şey yazma:
{{"sentences": [{{"text": "...", "notes": [1, 2]}}]}}"""

_STOPWORDS = frozenset(
    "acaba ama ancak bazı belki ben beri bile bir biri birkaç birçok böyle bu buna bunda bundan bunlar bunu "
    "bunun burada çok çünkü da daha dahi de değil diye en gibi göre hem hep her hiç için ile ise kadar ki kim "
    "mı mi mu mü nasıl ne neden nerede niye o olan olarak olduğu oldukça olup olur ona ondan onlar onu onun "
    "öyle sonra şu şuna şunu tüm üzere ve veya ya yani yine zaten".split()
)


@dataclass(frozen=True)
class AnswerSentence:
    text: str
    notes: list[str]        # atıf yapılan notların hash'leri, aramadaki sıralarıyla

    def to_json(self) -> dict:
        return {"text": self.text, "notes": list(self.notes)}


def answers_enabled() -> bool:
    """NOTEPROOF_SEARCH_ANSWERS açık mı? Varsayılan kapalı: pilotta Groq kotası etiket önerilerine kalır."""
    return os.environ.get(ENV_SEARCH_ANSWERS, "").strip().lower() in {"1", "true", "on", "yes"}


def _fold(text: str) -> str:
    text = text.replace("I", "ı").replace("İ", "i").lower()
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


_STOP_FOLDED = frozenset(_fold(w) for w in _STOPWORDS)


def _words(text: str) -> set[str]:
    """Anlamlı sözcükler: en az 4 harf, sık geçen bağlaçlar hariç. Türkçe eklerden etkilenmemek için ilk 5 harf."""
    return {w[:5] for w in re.findall(r"[a-z0-9ı]{4,}", _fold(text)) if w not in _STOP_FOLDED}


def _note_text(card: NoteCard, vocabulary: Vocabulary) -> str:
    topics = ", ".join(_label(vocabulary, t) for t in card.topics)
    return f"{card.title}. {topics}. {card.summary}"


def _label(vocabulary: Vocabulary, concept_id: str) -> str:
    try:
        return vocabulary.get(concept_id).label_tr
    except KeyError:
        return concept_id


def _query_text(vocabulary: Vocabulary, course: str | None, topic: str | None, q: str | None) -> str:
    parts = []
    if q:
        parts.append(f'"{q}"')
    if topic:
        parts.append(f"konu: {_label(vocabulary, topic)}")
    if course:
        parts.append(f"ders: {_label(vocabulary, course)}")
    return ", ".join(parts) or "bütün notlar"


def build_prompt(cards: list[NoteCard], vocabulary: Vocabulary, *, course: str | None = None,
                 topic: str | None = None, q: str | None = None) -> str:
    lines = []
    for i, card in enumerate(cards, start=1):
        topics = ", ".join(_label(vocabulary, t) for t in card.topics)
        summary = " ".join(card.summary.split()) or "(özet yok)"
        lines.append(f"[{i}] Başlık: {card.title}\n    Konular: {topics}\n    Özet: {summary}")
    return PROMPT.format(query=_query_text(vocabulary, course, topic, q), notes="\n".join(lines),
                         max_sentences=MAX_SENTENCES)


def parse_answer(raw: str, cards: list[NoteCard], vocabulary: Vocabulary) -> list[AnswerSentence]:
    """Modelin yanıtını okur ve grafikle denetler; kurala uymayan cümleler atılır."""
    match = re.search(r"\{.*\}", raw or "", re.S)
    if not match:
        return []
    try:
        data = json.loads(match.group(0))
    except json.JSONDecodeError:
        return []
    items = data.get("sentences") if isinstance(data, dict) else None
    if not isinstance(items, list):
        return []

    note_words = [_words(_note_text(card, vocabulary)) for card in cards]
    sentences: list[AnswerSentence] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        text = " ".join(str(item.get("text", "")).split())
        refs = item.get("notes")
        if not text or len(text) > MAX_SENTENCE_CHARS or not isinstance(refs, list):
            continue
        # Aramada olmayan bir nota atıf yapan cümle bütünüyle atılır: uydurma bir kaynak demektir.
        numbers = [r for r in refs if isinstance(r, int) and not isinstance(r, bool)]
        if not numbers or len(numbers) != len(refs) or any(not 1 <= n <= len(cards) for n in numbers):
            continue
        numbers = list(dict.fromkeys(numbers))
        cited_words = set().union(*(note_words[n - 1] for n in numbers))
        if len(_words(text) & cited_words) < MIN_SHARED_WORDS:
            continue
        sentences.append(AnswerSentence(text=text, notes=[cards[n - 1].note_hash for n in numbers]))
        if len(sentences) == MAX_SENTENCES:
            break
    return sentences


class _Cache:
    def __init__(self, size: int) -> None:
        self._size = size
        self._data: OrderedDict[tuple, list[AnswerSentence]] = OrderedDict()
        self._lock = Lock()

    def get(self, key: tuple) -> list[AnswerSentence] | None:
        with self._lock:
            if key in self._data:
                self._data.move_to_end(key)
                return self._data[key]
            return None

    def put(self, key: tuple, value: list[AnswerSentence]) -> None:
        with self._lock:
            self._data[key] = value
            self._data.move_to_end(key)
            while len(self._data) > self._size:
                self._data.popitem(last=False)


_cache = _Cache(CACHE_SIZE)


# NP-CONTRACT(02#5.6): imza sabit. Yanıt yoksa boş liste; hiçbir durumda istisna fırlatmaz.
def answer_from_cards(
    cards: list[NoteCard], llm: LLMClient | None, vocabulary: Vocabulary, *,
    course: str | None = None, topic: str | None = None, q: str | None = None,
) -> list[AnswerSentence]:
    """Aramanın bulduğu notlardan atıflı yanıt. Özellik kapalıysa, model yoksa ya da not yoksa boş liste."""
    if llm is None or not cards:
        return []
    cards = cards[:MAX_NOTES]
    if not any(card.summary.strip() for card in cards):
        return []  # özetsiz notlarda model yalnızca başlıktan yazar; o da tahmin olur
    key = (course, topic, (q or "").strip().lower(), tuple(c.note_hash for c in cards))
    cached = _cache.get(key)
    if cached is not None:
        return cached
    try:
        raw = llm.complete(build_prompt(cards, vocabulary, course=course, topic=topic, q=q), system=SYSTEM)
    except Exception as exc:  # noqa: BLE001 — model hatası aramayı bozmaz
        log.warning("Arama yanıtı alınamadı: %s", exc)
        return []
    sentences = parse_answer(raw, cards, vocabulary)
    _cache.put(key, sentences)
    return sentences
