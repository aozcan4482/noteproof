# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S6
# contract: 02#5.4 CopyChecker.add, RegisteredNote
# depends:  copywarn.CopyChecker, copywarn.RegisteredNote, core.ns
# status:   wip
"""Kopya havuzunu grafikten kurma (ARD-6).

CopyChecker (Emine) notları bellekte tutar; sunucu yeniden başlayınca havuz boş kalırsa yeni notlar önceki
notlarla karşılaştırılamaz ve olası kopyalar kaçar (S6). Bu yüzden açılışta grafikteki her not, kayıt
servisinin data/text/<hash>.txt dosyasına yazdığı metinle havuza yeniden eklenir.
"""

from __future__ import annotations

import logging
import pathlib
from typing import TYPE_CHECKING

from copywarn import CopyChecker, RegisteredNote
from core.ns import NAMESPACE

from .lookup import proof_url

if TYPE_CHECKING:
    import pyoxigraph

log = logging.getLogger(__name__)

RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
PROV = "http://www.w3.org/ns/prov#"
SCHEMA = "https://schema.org/"


def _value(graph: "pyoxigraph.Store", subject, predicate: str) -> str:
    import pyoxigraph

    for quad in graph.quads_for_pattern(subject, pyoxigraph.NamedNode(predicate), None):
        return quad.object.value
    return ""


def load_copy_pool(graph: "pyoxigraph.Store", root: pathlib.Path) -> CopyChecker:
    """Grafikteki bütün notlarla dolu bir CopyChecker. Metin dosyası olmayan not atlanır ve günlüğe yazılır."""
    import pyoxigraph

    checker = CopyChecker()
    loaded = 0
    for quad in graph.quads_for_pattern(None, pyoxigraph.NamedNode(RDF_TYPE), pyoxigraph.NamedNode(f"{NAMESPACE}Note")):
        note = quad.subject
        note_hash = _value(graph, note, f"{NAMESPACE}noteHash")
        text_file = root / "text" / f"{note_hash}.txt"
        if not note_hash or not text_file.is_file():
            log.warning("Kopya havuzu: %s için metin dosyası yok, atlandı", note_hash or note.value)
            continue
        registration = next(iter(graph.quads_for_pattern(note, pyoxigraph.NamedNode(PROV + "wasGeneratedBy"), None)),
                            None)
        account = next(iter(graph.quads_for_pattern(note, pyoxigraph.NamedNode(PROV + "wasAttributedTo"), None)), None)
        checker.add(RegisteredNote(
            note_id=note_hash,
            text=text_file.read_text(encoding="utf-8"),
            author=_value(graph, account.object, SCHEMA + "alternateName") if account else "",
            registered_at=_value(graph, registration.object, PROV + "endedAtTime") if registration else "",
            proof=proof_url(note_hash),
        ))
        loaded += 1
    log.info("Kopya havuzu grafikten kuruldu: %d not", loaded)
    return checker
