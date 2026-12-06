# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S1
# contract: 02#3 np:status (superseded), 02#4 prov:wasRevisionOf; 02#7 POST /api/notes revisionOf (öneri, 02#9)
# depends:  core.ns
# status:   stable
"""Revizyon kuralları (ARD-8): zaman damgalanmış bir not düzenlenmez, yeni sürüm yeni bir nottur.

01 bölüm 5: "Zaman damgalanmış bir not düzenlenmez; yeni sürüm yeni bir nottur (prov:wasRevisionOf)."
Yazar onay gövdesinde revisionOf ile önceki notunun hash'ini verir. Yeni not prov:wasRevisionOf ile ona
bağlanır, önceki not "superseded" olur. Önceki notun dosyası, proof'u ve zincirdeki kökü olduğu gibi kalır:
"o tarihte bu dosya vardı" kanıtı geçerliliğini korur, yalnızca güncel sürüm olmaktan çıkar.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from core.ns import NAMESPACE, note_iri

if TYPE_CHECKING:
    import pyoxigraph

RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
PROV = "http://www.w3.org/ns/prov#"
STATUS_SUPERSEDED = "superseded"   # 02 bölüm 3
STATUS_TIMESTAMPED = "timestamped"
STATUS_REGISTERED = "registered"


class RevisionError(ValueError):
    """revisionOf geçersiz (422 invalid_request); mesaj kullanıcıya gösterilebilir."""


def _nn(iri: str) -> "pyoxigraph.NamedNode":
    import pyoxigraph

    return pyoxigraph.NamedNode(iri)


def _objects(graph: "pyoxigraph.Store", subject, predicate: str) -> list:
    return [q.object for q in graph.quads_for_pattern(subject, _nn(predicate), None)]


def status_of(graph: "pyoxigraph.Store", note_hash: str) -> str | None:
    found = _objects(graph, _nn(note_iri(note_hash)), f"{NAMESPACE}status")
    return found[0].value if found else None


def check_revision(graph: "pyoxigraph.Store", earlier_hash: str, account: str) -> None:
    """Önceki not var mı, aynı hesabın mı ve hâlâ güncel sürüm mü? Değilse RevisionError."""
    try:
        earlier = _nn(note_iri(earlier_hash))
    except ValueError as exc:
        raise RevisionError("revisionOf küçük harfli 64 karakterlik bir not hash'i olmalı.") from exc
    if not any(graph.quads_for_pattern(earlier, _nn(RDF_TYPE), _nn(f"{NAMESPACE}Note"))):
        raise RevisionError("revisionOf ile verilen not arşivde yok.")
    authors = {o.value for o in _objects(graph, earlier, PROV + "wasAttributedTo")}
    if account not in authors:
        # Başkasının notunun "yeni sürümü" olunamaz; benzer bir not yükleniyorsa o olası kopya uyarısıdır (S6).
        raise RevisionError("Yalnızca kendi notunun yeni sürümünü kaydedebilirsin.")
    if status_of(graph, earlier_hash) == STATUS_SUPERSEDED:
        raise RevisionError("Bu notun zaten daha yeni bir sürümü var; en son sürümün yeni sürümünü kaydet.")


def set_status(graph: "pyoxigraph.Store", note_hash: str, status: str) -> None:
    """np:status'u tek bir değere çeker: önce yeni değer eklenir, sonra eskiler silinir (not durumsuz kalmaz)."""
    import pyoxigraph

    note = _nn(note_iri(note_hash))
    graph.add(pyoxigraph.Quad(note, _nn(f"{NAMESPACE}status"), pyoxigraph.Literal(status)))
    for quad in list(graph.quads_for_pattern(note, _nn(f"{NAMESPACE}status"), None)):
        if quad.object.value != status:
            graph.remove(quad)


def mark_superseded(graph: "pyoxigraph.Store", earlier_hash: str) -> None:
    set_status(graph, earlier_hash, STATUS_SUPERSEDED)


def restore_current(graph: "pyoxigraph.Store", note_hash: str) -> None:
    """Yeni sürümü kaldırılan notu yeniden güncel yapar: proof'u varsa timestamped, yoksa registered."""
    has_proof = bool(_objects(graph, _nn(note_iri(note_hash)), f"{NAMESPACE}hasProof"))
    set_status(graph, note_hash, STATUS_TIMESTAMPED if has_proof else STATUS_REGISTERED)
