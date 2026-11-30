# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S1, S2, S7
# contract: 02#4 np:Proof, np:DailyTimestamp, np:hasProof; 02#6 proof dosyası; 02#3 np:status
# depends:  anchor.proof.verify_offline, core.ns, core.config.data_dir, core.graph.open_store
# status:   wip
"""Proof eşitleme: timestamp servisinin ürettiği proof'ları grafiğe işler (proposal aktivite adımı 13).

Günlük iş (anchor.daily, Burak) onaylanan her not için data/proofs/<hash>.json yazar. Bu modül o dosyaları
okur ve her biri için:
1. Not grafikte kayıtlı mı ve proof dosyası o nota mı ait (dosya adı = noteHash)?
2. Ağ signet ya da regtest mi? Mainnet kabul edilmez (01 bölüm 5, 03 bölüm 9).
3. anchor.proof.verify_offline ile kayıtlı not dosyası bu proof'un hash'ine ve Merkle path'ine uyuyor mu?
Hepsi geçerse not "timestamped" olur ve np:hasProof ile proof'a bağlanır; proof ve günlük timestamp
02 bölüm 4'teki terimlerle grafiğe girer. Kayıt servisi proof üretmez, yalnızca okur.

İki yoldan çalışır:
- Sunucunun içinde: açılışta bir kez ve SYNC_INTERVAL_SECONDS'ta bir (app.py). Oxigraph aynı depoyu iki
  süreçte açamadığı için sunucu açıkken asıl yol budur.
- Komut satırından, sunucu kapalıyken: python -m register.sync_proofs [--proofs data/proofs]

Tekrar çalıştırmak zarar vermez: zaten bağlanmış proof'lar atlanır.
"""

from __future__ import annotations

import argparse
import json
import logging
import pathlib
import sys
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from anchor import proof as anchor_proof
from core.config import data_dir
from core.ns import NAMESPACE, note_iri, proof_iri, timestamp_iri

if TYPE_CHECKING:
    import pyoxigraph

log = logging.getLogger(__name__)

SYNC_INTERVAL_SECONDS = 300  # günlük iş 23:00'te; proof en geç 5 dakika sonra "Kanıtlandı" görünür
ALLOWED_NETWORKS = ("signet", "regtest")
STATUS_TIMESTAMPED = "timestamped"  # 02 bölüm 3

RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
XSD = "http://www.w3.org/2001/XMLSchema#"


@dataclass
class SyncResult:
    synced: list[str] = field(default_factory=list)    # bu çalışmada bağlanan notların hash'leri
    already: list[str] = field(default_factory=list)   # önceden bağlanmış olanlar
    failed: list[tuple[str, str]] = field(default_factory=list)  # (dosya adı, neden)


def _nn(iri: str) -> "pyoxigraph.NamedNode":
    import pyoxigraph

    return pyoxigraph.NamedNode(iri)


def _lit(value, datatype: str | None = None) -> "pyoxigraph.Literal":
    import pyoxigraph

    return pyoxigraph.Literal(str(value), datatype=_nn(XSD + datatype) if datatype else None)


def _np(local: str) -> "pyoxigraph.NamedNode":
    return _nn(f"{NAMESPACE}{local}")


def _note_file(notes_dir: pathlib.Path, note_hash: str) -> pathlib.Path | None:
    """Kayıt servisinin yazdığı data/notes/<hash>.<uzantı> dosyası."""
    found = sorted(notes_dir.glob(f"{note_hash}.*"))
    return found[0] if found else None


def _proof_quads(proof: dict) -> list["pyoxigraph.Quad"]:
    """Not → proof bağı, proof ve günlük timestamp üçlüleri (02 bölüm 4 ve 6)."""
    import pyoxigraph

    h, txid = proof["noteHash"], proof["txid"]
    note, prf, ts = _nn(note_iri(h)), _nn(proof_iri(h)), _nn(timestamp_iri(txid))
    block = [
        (_np("merkleRoot"), _lit(proof["merkleRoot"])),
        (_np("txid"), _lit(txid)),
        (_np("network"), _lit(proof["network"])),
        (_np("blockHeight"), _lit(int(proof["blockHeight"]), "integer")),
        (_np("blockHash"), _lit(proof["blockHash"])),
        (_np("blockTime"), _lit(proof["blockTime"], "dateTime")),
    ]
    quads = [
        pyoxigraph.Quad(note, _np("hasProof"), prf),
        pyoxigraph.Quad(note, _np("status"), _lit(STATUS_TIMESTAMPED)),
        pyoxigraph.Quad(prf, _nn(RDF_TYPE), _np("Proof")),
        pyoxigraph.Quad(prf, _np("noteHash"), _lit(h)),
        pyoxigraph.Quad(ts, _nn(RDF_TYPE), _np("DailyTimestamp")),
    ]
    # Proof ve günlük timestamp aynı blok bilgisini taşır (02 bölüm 4); bir işlemdeki bütün notların proof'u
    # aynı timestamp düğümünü gösterir.
    quads += [pyoxigraph.Quad(prf, p, o) for p, o in block]
    quads += [pyoxigraph.Quad(ts, p, o) for p, o in block]
    return quads


def _check(proof_path: pathlib.Path, graph: "pyoxigraph.Store", notes_dir: pathlib.Path) -> dict:
    """Proof dosyasını okur ve denetler; geçerse proof sözlüğünü döndürür, geçmezse ValueError."""
    try:
        proof = json.loads(proof_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError(f"proof dosyası okunamadı ({exc})") from exc
    required = ("noteHash", "txid", "merkleRoot", "network", "blockHeight", "blockHash", "blockTime", "merklePath")
    missing = [key for key in required if not isinstance(proof, dict) or key not in proof]
    if missing:
        raise ValueError(f"proof dosyasında alan eksik: {', '.join(missing)}")
    note_hash = proof["noteHash"]
    if note_hash != proof_path.stem:
        raise ValueError("dosya adı proof'taki noteHash ile aynı değil")
    if proof["network"] not in ALLOWED_NETWORKS:
        raise ValueError(f"ağ kabul edilmiyor: {proof['network']!r} (yalnızca signet ve regtest)")
    try:
        note = _nn(note_iri(note_hash))
    except ValueError as exc:
        raise ValueError(f"noteHash geçersiz: {exc}") from exc
    if not any(graph.quads_for_pattern(note, _nn(RDF_TYPE), _np("Note"))):
        raise ValueError("not grafikte kayıtlı değil")
    note_file = _note_file(notes_dir, note_hash)
    if note_file is None:
        raise ValueError("not dosyası data/notes/ altında yok")
    ok, reason = anchor_proof.verify_offline(proof, note_file.read_bytes())
    if not ok:
        raise ValueError(f"proof not dosyasıyla doğrulanmadı: {reason}")
    return proof


def sync_proofs(graph: "pyoxigraph.Store", root: pathlib.Path | None = None,
                proofs_dir: pathlib.Path | None = None) -> SyncResult:
    """data/proofs/ altındaki proof'ları grafiğe işler. Hatalı proof'lar atlanır ve sonuçta raporlanır."""
    root = root if root is not None else data_dir()
    proofs_dir = proofs_dir if proofs_dir is not None else root / "proofs"
    result = SyncResult()
    if not proofs_dir.is_dir():
        return result

    for proof_path in sorted(proofs_dir.glob("*.json")):
        note_hash = proof_path.stem
        try:
            already = any(graph.quads_for_pattern(_nn(note_iri(note_hash)), _np("hasProof"), None))
        except ValueError:
            already = False
        if already:
            result.already.append(note_hash)
            continue
        try:
            proof = _check(proof_path, graph, root / "notes")
        except ValueError as exc:
            log.warning("Proof atlandı: %s — %s", proof_path.name, exc)
            result.failed.append((proof_path.name, str(exc)))
            continue
        # Önce yeni üçlüler (tek işlem), sonra eski durum silinir: arada kesilirse bir sonraki çalışma
        # "registered"ı yine siler; not hiçbir an durumsuz kalmaz.
        graph.extend(_proof_quads(proof))
        note = _nn(note_iri(note_hash))
        for quad in list(graph.quads_for_pattern(note, _np("status"), None)):
            if quad.object.value != STATUS_TIMESTAMPED:
                graph.remove(quad)
        log.info("Proof bağlandı: %s (txid %s)", note_hash, proof["txid"])
        result.synced.append(note_hash)
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m register.sync_proofs",
        description="data/proofs/ altındaki proof'ları grafiğe işler. Sunucu kapalıyken kullanılır; "
                    "açıkken sunucu bunu kendisi yapar.",
    )
    parser.add_argument("--proofs", type=pathlib.Path, default=None, help="proof klasörü (varsayılan data/proofs)")
    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    from core.graph import open_store

    try:
        graph = open_store()
    except OSError as exc:
        print(f"Grafik deposu açılamadı: {exc}\nSunucu açıksa bu komuta gerek yok: sunucu proof'ları "
              f"{SYNC_INTERVAL_SECONDS // 60} dakikada bir kendisi eşitler.", file=sys.stderr)
        return 2
    result = sync_proofs(graph, proofs_dir=args.proofs)
    graph.flush()
    print(f"Bağlanan: {len(result.synced)} · Zaten bağlı: {len(result.already)} · Atlanan: {len(result.failed)}")
    for name, reason in result.failed:
        print(f"  atlandı: {name} — {reason}")
    return 1 if result.failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
