# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S3, S4
# contract: 01#6 O2 ve O6 (etiket kısmı); 02#4 np:tagsConfirmed, np:course, np:topic; 02#5.2 validate_note
# depends:  shapes.validate.validate_note, core.ns, core.config.data_dir
# status:   wip
"""O2 ve O6'nın etiket kısmının ölçümü (ARD-9, final teslim): python -m register.report

01 bölüm 6:
- O2: onaylı etiketleri shape'lerden geçen pilot notlarının oranı. Hedef %100.
- O6: 32 byte'lık kök dışında veri taşıyan OP_RETURN sayısı + yazarın onaylamadığı kayıtlı etiket sayısı.
  Hedef 0. Zincir kısmını anchor.report (Burak) ölçer; etiket kısmı kayıt servisinin grafiğindedir ve burada
  ölçülür. İki sayı final raporunda toplanır.

Her not, kayıt anındaki gibi shapes.validate.validate_note (Eylem) ile yeniden denetlenir. "Onaylanmamış etiket":
np:tagsConfirmed değeri true olmayan bir notun ders ve konu etiketleri. Kayıt servisi böyle bir notu hiç
yazmaz (G4); bu ölçüm bunu sonradan, pilot grafiği üzerinde kanıtlar.

Depo salt-okunur açılır: sunucu açıkken de çalışır ve grafiği değiştirmez.
--since (dahil) / --until (hariç) pilot penceresini kayıt zamanına (prov:endedAtTime) göre süzer.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from datetime import datetime, timezone
from typing import TYPE_CHECKING

import rdflib

from core.config import data_dir
from core.ns import NAMESPACE
from shapes.validate import validate_note

if TYPE_CHECKING:
    import pyoxigraph

RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
PROV = "http://www.w3.org/ns/prov#"
XSD_BOOLEAN = "http://www.w3.org/2001/XMLSchema#boolean"


def parse_time(text: str) -> datetime:
    """ISO tarih ya da zaman; saat dilimi yoksa UTC (anchor.report ile aynı yorum)."""
    value = datetime.fromisoformat(text.replace("Z", "+00:00"))
    return value if value.tzinfo else value.replace(tzinfo=timezone.utc)


def _nn(iri: str) -> "pyoxigraph.NamedNode":
    import pyoxigraph

    return pyoxigraph.NamedNode(iri)


def _first(graph: "pyoxigraph.Store", subject, predicate: str):
    for quad in graph.quads_for_pattern(subject, _nn(predicate), None):
        return quad.object
    return None


def _to_rdflib(term) -> rdflib.term.Node:
    import pyoxigraph

    if isinstance(term, pyoxigraph.NamedNode):
        return rdflib.URIRef(term.value)
    if isinstance(term, pyoxigraph.BlankNode):
        return rdflib.BNode(term.value)
    datatype = term.datatype.value if term.datatype is not None else None
    if term.language:
        return rdflib.Literal(term.value, lang=term.language)
    return rdflib.Literal(term.value, datatype=rdflib.URIRef(datatype) if datatype else None)


def _note_graph(graph: "pyoxigraph.Store", note) -> rdflib.Graph:
    """Notun kendi üçlüleri; validate_note sözlüğü kendisi ekler (02#5.2)."""
    g = rdflib.Graph()
    for quad in graph.quads_for_pattern(note, None, None):
        g.add((_to_rdflib(quad.subject), _to_rdflib(quad.predicate), _to_rdflib(quad.object)))
    return g


def _confirmed(graph: "pyoxigraph.Store", note) -> bool:
    value = _first(graph, note, f"{NAMESPACE}tagsConfirmed")
    return value is not None and value.value in ("true", "1") and (
        value.datatype is None or value.datatype.value == XSD_BOOLEAN)


def build_report(graph: "pyoxigraph.Store", since: datetime | None = None, until: datetime | None = None) -> dict:
    """O2 ve O6'nın etiket kısmı; uymayan notlar hash ve ihlalleriyle listelenir (not içeriği yok)."""
    total = conforming = unconfirmed_tags = 0
    failures: list[dict] = []
    for quad in graph.quads_for_pattern(None, _nn(RDF_TYPE), _nn(f"{NAMESPACE}Note")):
        note = quad.subject
        registration = _first(graph, note, PROV + "wasGeneratedBy")
        ended = _first(graph, registration, PROV + "endedAtTime") if registration is not None else None
        when = parse_time(ended.value) if ended is not None else None
        if (since and (when is None or when < since)) or (until and (when is None or when >= until)):
            continue
        total += 1
        note_hash = (_first(graph, note, f"{NAMESPACE}noteHash") or note).value
        report = validate_note(_note_graph(graph, note))
        if report.conforms:
            conforming += 1
        else:
            failures.append({"noteHash": note_hash,
                             "violations": [{"path": v.path, "message": v.message} for v in report.violations]})
        if not _confirmed(graph, note):
            tags = list(graph.quads_for_pattern(note, _nn(f"{NAMESPACE}course"), None))
            tags += list(graph.quads_for_pattern(note, _nn(f"{NAMESPACE}topic"), None))
            unconfirmed_tags += len(tags)

    return {
        "window": {"since": since.isoformat() if since else None, "until": until.isoformat() if until else None},
        "notes": total,
        "O2": {
            "conforming": conforming,
            "total": total,
            "percent": round(100 * conforming / total, 1) if total else None,
            "target": 100,
            "method": "every stored note re-validated with shapes.validate.validate_note (NoteShape)",
        },
        "O6_labels": {
            "unconfirmedTags": unconfirmed_tags,
            "target": 0,
            "method": "course and topic tags of notes whose np:tagsConfirmed is not true",
        },
        "nonConforming": failures,
    }


def open_read_only(path: pathlib.Path | None = None) -> "pyoxigraph.Store":
    """Grafik deposunu salt-okunur açar: sunucu açıkken de çalışır, hiçbir şey yazmaz."""
    import pyoxigraph

    target = path if path is not None else data_dir() / "graph"
    if not target.is_dir():
        raise FileNotFoundError(f"grafik deposu yok: {target}")
    return pyoxigraph.Store.read_only(str(target))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m register.report",
                                     description="O2 ve O6'nın etiket kısmını grafikten ölçer (salt-okunur).")
    parser.add_argument("--since", type=parse_time, help="pencere başı, dahil (ör. 2026-12-05)")
    parser.add_argument("--until", type=parse_time, help="pencere sonu, hariç (ör. 2026-12-09)")
    parser.add_argument("--out", type=pathlib.Path, help="JSON'u bu dosyaya da yaz")
    args = parser.parse_args(argv)
    try:
        graph = open_read_only()
    except (OSError, FileNotFoundError) as exc:
        print(f"Grafik deposu açılamadı: {exc}", file=sys.stderr)
        return 2
    report = build_report(graph, args.since, args.until)
    text = json.dumps(report, ensure_ascii=False, indent=2)
    print(text)
    if args.out:
        args.out.write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
