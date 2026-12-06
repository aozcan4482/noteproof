# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S1, S6
# contract: 02#2 data/ düzeni, 02#3 IRI şeması, 02#4 veri modeli
# depends:  core.ns, core.config.data_dir, core.graph.open_store
# status:   stable
"""Bildirilen bir notun arşivden kaldırılması (ARD-8), yönetici komutu:

    python -m register.remove <hash>          # neyin silineceğini gösterir, hiçbir şey silmez
    python -m register.remove <hash> --yes    # siler

Silinenler: data/notes/<hash>.*, data/text/<hash>.txt, data/proofs/<hash>.json ve grafikte notun, kayıt
aktivitesinin, proof düğümünün üçlüleri ile nota bağlı olası kopya uyarıları ve nota işaret eden bağlar
(ör. bir sonraki sürümün prov:wasRevisionOf'u). Kaldırılan not bir revizyonsa önceki sürüm yeniden güncel olur.

Silinmeyenler: zincirdeki kök (değiştirilemez ve yalnızca 32 byte'lık bir özet olduğu için not içeriği
taşımaz, 01 bölüm 5), aynı işlemdeki diğer notlar ve günlük timestamp düğümü, hesap, zaman damgası kuyruğu.

Arşivin kurallarına uymayan notlar içindir (ör. başkasının materyali, 01 bölüm 5). Sistem karar vermez; kararı
insanlar verir, bu komut yalnızca uygular. Oxigraph deposu iki süreçte açılamadığı için sunucu kapalıyken
çalışır; kopya havuzu sunucu açılırken grafikten yeniden kurulduğu için kaldırılan not ondan da çıkar.
"""

from __future__ import annotations

import argparse
import logging
import pathlib
import sys
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from core.config import data_dir
from core.ns import NAMESPACE, note_iri, proof_iri, registration_iri

from . import revision

if TYPE_CHECKING:
    import pyoxigraph

log = logging.getLogger(__name__)

RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
PROV = "http://www.w3.org/ns/prov#"


class NoteNotFound(LookupError):
    """Grafikte böyle bir not yok."""


@dataclass
class RemovalPlan:
    note_hash: str
    quads: list = field(default_factory=list)            # silinecek üçlüler
    files: list[pathlib.Path] = field(default_factory=list)
    restore: str | None = None                           # yeniden güncel olacak önceki sürümün hash'i


def _nn(iri: str) -> "pyoxigraph.NamedNode":
    import pyoxigraph

    return pyoxigraph.NamedNode(iri)


def plan_removal(graph: "pyoxigraph.Store", note_hash: str, root: pathlib.Path | None = None) -> RemovalPlan:
    """Neyin silineceğini hesaplar; hiçbir şeyi değiştirmez."""
    root = root if root is not None else data_dir()
    try:
        note = _nn(note_iri(note_hash))
    except ValueError as exc:
        raise NoteNotFound(f"geçersiz hash: {exc}") from exc
    if not any(graph.quads_for_pattern(note, _nn(RDF_TYPE), _nn(f"{NAMESPACE}Note"))):
        raise NoteNotFound(f"grafikte böyle bir not yok: {note_hash}")

    plan = RemovalPlan(note_hash)
    seen: set = set()

    def take(quads) -> None:
        for quad in quads:
            if quad not in seen:
                seen.add(quad)
                plan.quads.append(quad)

    # Notun, kaydın ve proof düğümünün kendi üçlüleri.
    for subject in (note, _nn(registration_iri(note_hash)), _nn(proof_iri(note_hash))):
        take(graph.quads_for_pattern(subject, None, None))
    # Nota bağlı olası kopya uyarıları (sonraki ya da önceki not olarak): uyarı düğümü bütünüyle gider.
    for predicate in ("laterNote", "earlierNote"):
        for link in list(graph.quads_for_pattern(None, _nn(f"{NAMESPACE}{predicate}"), note)):
            take(graph.quads_for_pattern(link.subject, None, None))
    # Nota işaret eden diğer bağlar (ör. sonraki sürümün prov:wasRevisionOf'u): sarkan bağ kalmaz.
    take(graph.quads_for_pattern(None, None, note))

    for quad in graph.quads_for_pattern(note, _nn(PROV + "wasRevisionOf"), None):
        earlier = quad.object.value
        if earlier.startswith(f"{NAMESPACE}note/"):
            plan.restore = earlier[len(f"{NAMESPACE}note/"):]

    plan.files = sorted((root / "notes").glob(f"{note_hash}.*"))
    for path in (root / "text" / f"{note_hash}.txt", root / "proofs" / f"{note_hash}.json"):
        if path.is_file():
            plan.files.append(path)
    return plan


def apply_removal(graph: "pyoxigraph.Store", plan: RemovalPlan) -> None:
    """Planı uygular: önce üçlüler (proof eşitlemesi notu yeniden bağlamasın diye proof dosyası da gider)."""
    for quad in plan.quads:
        graph.remove(quad)
    if plan.restore:
        try:
            revision.restore_current(graph, plan.restore)
        except ValueError:
            log.warning("Önceki sürüm geri alınamadı: %s", plan.restore)
    for path in plan.files:
        path.unlink(missing_ok=True)
    log.info("Not arşivden kaldırıldı: %s (%d üçlü, %d dosya)", plan.note_hash, len(plan.quads), len(plan.files))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m register.remove",
        description="Bildirilen bir notu arşivden kaldırır (sunucu kapalıyken). Zincirdeki kök etkilenmez.",
    )
    parser.add_argument("note_hash", help="kaldırılacak notun SHA-256 hash'i")
    parser.add_argument("--yes", action="store_true", help="gerçekten sil (verilmezse yalnızca gösterir)")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    from core.graph import open_store

    try:
        graph = open_store()
    except OSError as exc:
        print(f"Grafik deposu açılamadı: {exc}\nSunucuyu durdurup yeniden deneyin.", file=sys.stderr)
        return 2
    try:
        plan = plan_removal(graph, args.note_hash.strip().lower())
    except NoteNotFound as exc:
        print(f"Kaldırılacak not bulunamadı: {exc}", file=sys.stderr)
        return 1

    print(f"Not: {plan.note_hash}")
    print(f"Silinecek: {len(plan.quads)} üçlü, {len(plan.files)} dosya")
    for path in plan.files:
        print(f"  {path}")
    if plan.restore:
        print(f"Önceki sürüm yeniden güncel olacak: {plan.restore}")
    print("Zincirdeki kök ve aynı işlemdeki diğer notlar etkilenmez.")
    if not args.yes:
        print("Hiçbir şey silinmedi. Silmek için komutu --yes ile yeniden çalıştırın.")
        return 0
    apply_removal(graph, plan)
    graph.flush()
    print("Kaldırıldı.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
