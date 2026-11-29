# NOTEPROOF-FILE
# module:   search
# owner:    erdener         second: aysu
# story:    S5, S6
# contract: 02#5.6 NoteCard, search_notes
# depends:  core.ns, core.config.data_dir, ontology.vocab.Vocabulary
# status:   wip
"""Not arama: ders, konu (alt konularıyla) ve metin süzgeci; sonuçlar not kartı olarak döner.

İki adımda çalışır:
1. Konu verilmişse konu ve bütün alt konuları sözlük grafiğinde bulunur: queries/topics.rq
   (skos:narrower*). Sözlük Oxigraph deposunda değil, ontology/courses.ttl'dedir; arama servisi depoya
   yazmadığı için sorgu sözlüğün kendi grafiği üzerinde çalışır.
2. Notlar Oxigraph deposundan okunur: queries/notes.rq, bulunan konular VALUES ile verilir. Olası kopya
   uyarıları queries/copies.rq ile okunur.

Metin araması (q) başlıkta ve özette yapılır; büyük/küçük harf ve Türkçe karakter farkı gözetilmez.
"""

from __future__ import annotations

import pathlib
from dataclasses import dataclass
from functools import lru_cache
from typing import TYPE_CHECKING

import rdflib

from core.config import data_dir
from core.ns import NAMESPACE, concept_iri
from ontology.vocab import Vocabulary

if TYPE_CHECKING:
    import pyoxigraph

QUERIES = pathlib.Path(__file__).with_name("queries")

PREFIXES = (
    f"PREFIX np: <{NAMESPACE}>\n"
    "PREFIX schema: <https://schema.org/>\n"
    "PREFIX prov: <http://www.w3.org/ns/prov#>\n"
    "PREFIX skos: <http://www.w3.org/2004/02/skos/core#>\n"
)

PROOF_PENDING = "pending"
PROOF_PROVEN = "proven"


class UnknownConcept(ValueError):
    """Aranan ders ya da konu sözlükte yok (API'de 422 invalid_request)."""


# NP-CONTRACT(02#5.6): alan adları ve türleri sabittir.
@dataclass(frozen=True)
class NoteCard:
    note_hash: str
    title: str
    course: str                  # "Course_SEN0401"
    topics: list[str]
    summary: str
    author: str                  # takma ad
    registered_at: str
    proof_status: str            # "pending" | "proven"
    possible_copy_of: str | None # önceki notun hash'i

    def to_json(self) -> dict:
        """02 bölüm 7'deki not kartı (camelCase)."""
        return {
            "noteHash": self.note_hash,
            "title": self.title,
            "course": self.course,
            "topics": list(self.topics),
            "summary": self.summary,
            "author": self.author,
            "registeredAt": self.registered_at,
            "proofStatus": self.proof_status,
            "possibleCopyOf": self.possible_copy_of,
        }


@lru_cache(maxsize=None)
def _query(name: str) -> str:
    return PREFIXES + (QUERIES / name).read_text(encoding="utf-8")


@lru_cache(maxsize=1)
def _vocabulary() -> Vocabulary:
    return Vocabulary.load()


@lru_cache(maxsize=1)
def _vocabulary_graph() -> rdflib.Graph:
    return _vocabulary().as_graph()


def _local_id(iri: str) -> str:
    return iri[len(NAMESPACE):] if iri.startswith(NAMESPACE) else iri


def _hash_of(note_iri: str) -> str:
    return note_iri.rsplit("/", 1)[-1]


_PLAIN = str.maketrans("çğıöşü", "cgiosu")


def _fold(text: str) -> str:
    """Arama için sadeleştirme: Türkçe küçük harf, sonra Türkçe harfler sade hâline ("İŞLEM" → "islem").

    Öğrenciler aramayı çoğu zaman Türkçe karakter kullanmadan yazar; "ucret" de "Ücret"i bulmalı.
    """
    return text.replace("İ", "i").replace("I", "ı").lower().translate(_PLAIN)


@lru_cache(maxsize=None)
def topic_with_narrower(topic: str) -> frozenset[str]:
    """Konu ve bütün alt konularının yerel kimlikleri (queries/topics.rq, skos:narrower*)."""
    if not _vocabulary().is_topic(topic):
        raise UnknownConcept(f"Sözlükte böyle bir konu yok: {topic}")
    rows = _vocabulary_graph().query(_query("topics.rq"), initBindings={"root": rdflib.URIRef(concept_iri(topic))})
    return frozenset(_local_id(str(row.topic)) for row in rows)


def _filters(course: str | None, topics: frozenset[str] | None) -> str:
    lines = []
    if course is not None:
        lines.append(f"VALUES ?course {{ <{concept_iri(course)}> }}")
    if topics is not None:
        values = " ".join(f"<{concept_iri(t)}>" for t in sorted(topics))
        lines.append(f"VALUES ?wanted {{ {values} }} ?note np:topic ?wanted .")
    return "\n  ".join(lines)


def _copies(store: "pyoxigraph.Store") -> dict[str, str]:
    """Sonraki notun hash'i → en yüksek skorlu önceki notun hash'i."""
    best: dict[str, tuple[float, str]] = {}
    for row in store.query(_query("copies.rq")):
        later, earlier, score = _hash_of(row["later"].value), _hash_of(row["earlier"].value), float(row["score"].value)
        if later not in best or score > best[later][0]:
            best[later] = (score, earlier)
    return {later: earlier for later, (_, earlier) in best.items()}


def _proof_file_exists(note_hash: str) -> bool:
    """anchor.daily proof dosyalarını data/proofs/<hash>.json olarak yazar (02 bölüm 2)."""
    try:
        return (data_dir() / "proofs" / f"{note_hash}.json").is_file()
    except ValueError:  # NOTEPROOF_DATA_DIR boş tanımlı: proof dosyasına bakılamaz, grafik yeter
        return False


# NP-CONTRACT(02#5.6): imza sabit. topic verilirse o konu ve bütün alt konuları aranır.
def search_notes(store: "pyoxigraph.Store", course: str | None = None, topic: str | None = None,
                 q: str | None = None) -> list[NoteCard]:
    """Süzgeçlere uyan notlar, en yeni kayıt önce. Bilinmeyen ders ya da konu için UnknownConcept."""
    if course is not None and not _vocabulary().is_course(course):
        raise UnknownConcept(f"Sözlükte böyle bir ders yok: {course}")
    topics = topic_with_narrower(topic) if topic is not None else None
    query = _query("notes.rq").replace("\n  #FILTERS\n", "\n  " + _filters(course, topics) + "\n")

    notes: dict[str, dict] = {}
    for row in store.query(query):
        h = row["hash"].value
        note = notes.setdefault(h, {
            "title": row["title"].value,
            "course": _local_id(row["course"].value),
            "topics": set(),
            "summary": row["abstract"].value if row["abstract"] is not None else "",
            "author": row["author"].value if row["author"] is not None else "",
            "registered_at": row["registeredAt"].value,
            "proven": False,
        })
        note["topics"].add(_local_id(row["topic"].value))
        note["proven"] = note["proven"] or row["proof"] is not None

    needle = _fold(q.strip()) if q and q.strip() else None
    copies = _copies(store) if notes else {}
    cards = [
        NoteCard(
            note_hash=h,
            title=n["title"],
            course=n["course"],
            topics=sorted(n["topics"]),
            summary=n["summary"],
            author=n["author"],
            registered_at=n["registered_at"],
            proof_status=PROOF_PROVEN if n["proven"] or _proof_file_exists(h) else PROOF_PENDING,
            possible_copy_of=copies.get(h),
        )
        for h, n in notes.items()
        if needle is None or needle in _fold(n["title"]) or needle in _fold(n["summary"])
    ]
    cards.sort(key=lambda c: (c.registered_at, c.note_hash), reverse=True)
    return cards
