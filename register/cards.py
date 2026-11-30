# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S5, S6, S7
# contract: 02#7 not kartı, GET /api/notes/{hash}, GET /api/notes/{hash}/proof, GET /api/vocabulary
# depends:  core.ns, core.config.data_dir, ontology.vocab.Vocabulary
# status:   wip
"""Okuma uç noktalarının verisi: not kartı, proof dosyası ve sözlük (proposal aktivite adımları 15–16).

Not kartı grafikten okunur; biçimi /api/search sonucundaki öğeyle aynıdır (02 bölüm 7), böylece arayüz
(Erdener) iki yanıtı aynı kodla gösterir. Proof dosyalarını timestamp servisi (Burak) data/proofs/ altına
yazar; kayıt servisi onları üretmez, yalnızca okur.
"""

from __future__ import annotations

import json
import pathlib
from typing import TYPE_CHECKING

from core.config import data_dir
from core.ns import NAMESPACE, note_iri
from ontology.vocab import Vocabulary

if TYPE_CHECKING:
    import pyoxigraph

PROV = "http://www.w3.org/ns/prov#"
SCHEMA = "https://schema.org/"
RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
_NOTE_PREFIX = f"{NAMESPACE}note/"


class ProofPending(LookupError):
    """Not var ama proof dosyası henüz üretilmedi (404 proof_pending)."""


def _nn(iri: str) -> "pyoxigraph.NamedNode":
    import pyoxigraph

    return pyoxigraph.NamedNode(iri)


def _objects(graph: "pyoxigraph.Store", subject, predicate: str) -> list:
    return [q.object for q in graph.quads_for_pattern(subject, _nn(predicate), None)]


def _first(graph: "pyoxigraph.Store", subject, predicate: str):
    found = _objects(graph, subject, predicate)
    return found[0] if found else None


def _local_id(iri: str) -> str:
    """{NS}Topic_FeeRate -> Topic_FeeRate (02 bölüm 3: API'de yerel kimlik geçer)."""
    return iri[len(NAMESPACE):] if iri.startswith(NAMESPACE) else iri


def _possible_copy_of(graph: "pyoxigraph.Store", note) -> str | None:
    """Bu nota bağlı en yüksek skorlu olası kopya uyarısının önceki notunun hash'i (yoksa None)."""
    best: tuple[float, str] | None = None
    for quad in graph.quads_for_pattern(None, _nn(f"{NAMESPACE}laterNote"), note):
        earlier = _first(graph, quad.subject, f"{NAMESPACE}earlierNote")
        score = _first(graph, quad.subject, f"{NAMESPACE}score")
        if earlier is None or not earlier.value.startswith(_NOTE_PREFIX):
            continue
        value = float(score.value) if score is not None else 0.0
        if best is None or value > best[0]:
            best = (value, earlier.value[len(_NOTE_PREFIX):])
    return best[1] if best else None


def note_card(graph: "pyoxigraph.Store", note_hash: str, root: pathlib.Path | None = None) -> dict | None:
    """02 bölüm 7'deki not kartı; not yoksa ya da hash geçersizse None."""
    try:
        note = _nn(note_iri(note_hash))
    except ValueError:
        return None
    if not any(graph.quads_for_pattern(note, _nn(RDF_TYPE), _nn(f"{NAMESPACE}Note"))):
        return None

    registration = _first(graph, note, PROV + "wasGeneratedBy")
    ended = _first(graph, registration, PROV + "endedAtTime") if registration is not None else None
    account = _first(graph, note, PROV + "wasAttributedTo")
    pseudonym = _first(graph, account, SCHEMA + "alternateName") if account is not None else None
    title = _first(graph, note, SCHEMA + "name")
    summary = _first(graph, note, SCHEMA + "abstract")
    course = _first(graph, note, f"{NAMESPACE}course")
    # Arama (Erdener, search/service.py) ile aynı kural: np:hasProof (sync_proofs bağladı) ya da proof dosyası
    # (anchor.daily yazdı, eşitleme henüz çalışmadı). İki uç nokta aynı not için aynı rozeti göstermeli (#80).
    proven = _first(graph, note, f"{NAMESPACE}hasProof") is not None or proof_file(note_hash, root).is_file()

    return {
        "noteHash": note_hash,
        "title": title.value if title is not None else "",
        "course": _local_id(course.value) if course is not None else "",
        "topics": sorted(_local_id(t.value) for t in _objects(graph, note, f"{NAMESPACE}topic")),
        "summary": summary.value if summary is not None else "",
        "author": pseudonym.value if pseudonym is not None else "",
        "registeredAt": ended.value if ended is not None else "",
        "proofStatus": "proven" if proven else "pending",
        "possibleCopyOf": _possible_copy_of(graph, note),
    }


def proof_file(note_hash: str, root: pathlib.Path | None = None) -> pathlib.Path:
    """data/proofs/<hash>.json (02 bölüm 2). note_hash önceden note_card ile doğrulanmış olmalı."""
    return (root if root is not None else data_dir()) / "proofs" / f"{note_hash}.json"


def read_proof(note_hash: str, root: pathlib.Path | None = None) -> dict:
    """Proof dosyasını (02 bölüm 6) olduğu gibi döndürür; yoksa ProofPending."""
    path = proof_file(note_hash, root)
    if not path.is_file():
        raise ProofPending(note_hash)
    return json.loads(path.read_text(encoding="utf-8"))


def vocabulary_response(vocabulary: Vocabulary) -> dict:
    """GET /api/vocabulary: dersler ve her dersin konuları (alt konular dahil, ağaç sırasıyla)."""
    return {
        "courses": [
            {
                "id": course.id,
                "labelTr": course.label_tr,
                "labelEn": course.label_en,
                "topics": [
                    {"id": t.id, "labelTr": t.label_tr, "labelEn": t.label_en, "broader": t.broader}
                    for t in vocabulary.topics(course.id)
                ],
            }
            for course in vocabulary.courses()
        ]
    }
