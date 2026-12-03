# NOTEPROOF-FILE
# module:   anchor
# owner:    burak           second: arda
# story:    S1, S2
# contract: -
# depends:  -
# status:   stable
"""O1 ve O6'nın zincir kısmını ölçen rapor (BRK-8).

O1 (01 bölüm 4): yüklendikten sonra 24 saat içinde Merkle path'i onaylı bir signet
işlemine karşı doğrulanan notların oranı. Hedef %100.
O6'nın zincir kısmı: 32 byte'lık kök dışında veri taşıyan OP_RETURN çıktısı sayısı.
Hedef 0. (O6'nın etiket kısmı kayıt servisinindir; burada ölçülmez.)

Her not için yapılan kontrol, proof sayfasının yaptığının aynısıdır:
    1. Notun batch'i onaylı mı?
    2. Merkle path, nottan batch'in köküne ulaşıyor mu?
    3. İşlem node'da, ana zincirde onaylı mı ve OP_RETURN'ünde bu kök var mı?
    4. Blok zamanı - kayıt zamanı <= 24 saat mi?

Notun durumu:
    on_time       dört kontrolün hepsi geçti                     -> O1'de başarılı
    late          1–3 geçti ama blok 24 saatten sonra geldi       -> O1'de başarısız
    invalid       path köke ulaşmıyor ya da işlem zincirde değil  -> O1'de başarısız
    not_anchored  kaydın üzerinden 24 saat geçti, batch onaylı değil -> O1'de başarısız
    open          kaydın üzerinden henüz 24 saat geçmedi, batch onaylı değil
                  -> sonucu henüz belli değil; O1'in paydasına girmez

Çalıştırma (pilot 5–9 Aralık için):
    python -m anchor.report --since 2026-12-05 --until 2026-12-10 --out report.json
--since dahil, --until hariçtir. Node'a bağlanmak için daily ile aynı NOTEPROOF_RPC_* ayarları kullanılır.
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from . import merkle, opreturn
from .daily import check_network
from .rpc import BitcoinRPC, RpcError
from .store import Batch, Store, default_db_path, path_from_json

WINDOW = timedelta(hours=24)
O1_TARGET = 1.0
O6_TARGET = 0


def parse_time(text: str) -> datetime:
    """ISO tarih ya da zaman. Saat dilimi yoksa UTC sayılır ("Z" de kabul edilir)."""
    value = datetime.fromisoformat(text.replace("Z", "+00:00"))
    if value.tzinfo is None:
        value = value.replace(tzinfo=timezone.utc)
    return value


def _iso(value: datetime) -> str:
    return value.astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _notes(store: Store, since: datetime | None, until: datetime | None) -> list[dict]:
    """Penceredeki notlar, kayıt sırasına göre. Zaman karşılaştırması Python'da yapılır:
    kuyrukta hem "+00:00" hem "Z" biçimi var, metin olarak karşılaştırmak yanlış sonuç verir."""
    rows = store.conn.execute(
        "SELECT note_hash, registered_at, batch_id, merkle_path FROM queue ORDER BY registered_at, rowid"
    ).fetchall()
    notes = []
    for row in rows:
        registered = parse_time(row["registered_at"])
        if since and registered < since:
            continue
        if until and registered >= until:
            continue
        notes.append({**dict(row), "registered": registered})
    return notes


def _check_batch_on_chain(rpc, batch: Batch) -> dict:
    """Batch'in onaylanan işlemini node'dan okur: zincirde mi, kök OP_RETURN'de mi, kaç OP_RETURN var."""
    result = {"batch": batch.id, "txid": batch.txid, "onChain": False, "reason": "",
              "opReturnOutputs": 0, "nonRootOutputs": 0}
    try:
        # Blok hash'i verildiği için node'da -txindex açık olmasa da işlem bulunur (proof.verify_on_chain gibi).
        tx = rpc.call("getrawtransaction", batch.txid, True, batch.block_hash)
    except RpcError as e:
        result["reason"] = f"İşlem proof'taki blokta bulunamadı ({e.message})"
        return result
    scripts = opreturn.op_return_outputs(tx)
    roots = [opreturn.parse_root(s) for s in scripts]
    result["opReturnOutputs"] = len(scripts)
    result["nonRootOutputs"] = sum(1 for r in roots if r is None)
    if tx.get("in_active_chain") is False or tx.get("confirmations", 0) < 1:
        result["reason"] = "İşlem ana zincirde onaylı değil"
    elif bytes.fromhex(batch.merkle_root) not in roots:
        result["reason"] = "İşlemin OP_RETURN çıktısında batch'in kökü yok"
    else:
        result["onChain"] = True
    return result


def _note_result(note: dict, batch: Batch | None, chain: dict | None, now: datetime) -> dict:
    entry = {"noteHash": note["note_hash"], "registeredAt": _iso(note["registered"]),
             "txid": None, "blockTime": None, "delayHours": None, "status": "", "reason": ""}
    if batch is None or batch.status != "confirmed":
        if now - note["registered"] < WINDOW:
            entry.update(status="open", reason="24 saat dolmadı, batch henüz onaylı değil")
        else:
            entry.update(status="not_anchored", reason="24 saat geçti, batch onaylı değil")
        return entry

    block_time = datetime.fromtimestamp(batch.block_time, timezone.utc)
    delay = block_time - note["registered"]
    entry.update(txid=batch.txid, blockTime=_iso(block_time), delayHours=round(delay.total_seconds() / 3600, 2))

    path = path_from_json(note["merkle_path"]) if note["merkle_path"] else []
    if not merkle.verify_path(bytes.fromhex(note["note_hash"]), path, bytes.fromhex(batch.merkle_root)):
        entry.update(status="invalid", reason="Merkle path köke ulaşmıyor")
    elif not chain["onChain"]:
        entry.update(status="invalid", reason=chain["reason"])
    elif delay > WINDOW:
        entry.update(status="late", reason="Blok, kayıttan 24 saat sonra geldi")
    else:
        entry.update(status="on_time")
    return entry


def build_report(store: Store, rpc, *, since: datetime | None = None, until: datetime | None = None,
                 now: datetime | None = None) -> dict:
    """Raporu sözlük olarak üretir. Node'dan yalnızca okur, hiçbir şey göndermez."""
    now = now or datetime.now(timezone.utc)
    network = check_network(rpc)  # mainnet'te çalışmaz (daily ile aynı kural)
    notes = _notes(store, since, until)

    batches: dict[int, Batch] = {}
    chains: dict[int, dict] = {}
    for note in notes:
        batch_id = note["batch_id"]
        if batch_id is None or batch_id in batches:
            continue
        batches[batch_id] = store.get_batch(batch_id)
        if batches[batch_id].status == "confirmed":
            chains[batch_id] = _check_batch_on_chain(rpc, batches[batch_id])

    results = [_note_result(n, batches.get(n["batch_id"]), chains.get(n["batch_id"]), now) for n in notes]
    counts = {s: sum(1 for r in results if r["status"] == s)
              for s in ("on_time", "late", "invalid", "not_anchored", "open")}
    measured = len(results) - counts["open"]
    non_root = sum(c["nonRootOutputs"] for c in chains.values())

    return {
        "generatedAt": _iso(now),
        "network": network,
        "window": {"since": _iso(since) if since else None, "until": _iso(until) if until else None},
        "o1": {
            "target": O1_TARGET,
            "value": round(counts["on_time"] / measured, 4) if measured else None,
            "met": counts["on_time"] == measured if measured else None,
            "notes": len(results),
            "measured": measured,
            "onTime": counts["on_time"],
            "late": counts["late"],
            "invalid": counts["invalid"],
            "notAnchored": counts["not_anchored"],
            "open": counts["open"],
            "details": results,
        },
        "o6Chain": {
            "target": O6_TARGET,
            "value": non_root,
            "met": non_root == O6_TARGET,
            "transactions": len(chains),
            "opReturnOutputs": sum(c["opReturnOutputs"] for c in chains.values()),
            "details": list(chains.values()),
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="NoteProof O1 ve O6 (zincir) ölçüm raporu")
    parser.add_argument("--db", default=str(default_db_path()), help="kuyruk veritabanı (varsayılan: %(default)s)")
    parser.add_argument("--since", type=parse_time, help="bu zamandan itibaren kaydedilen notlar (dahil), ör. 2026-12-05")
    parser.add_argument("--until", type=parse_time, help="bu zamana kadar kaydedilen notlar (hariç), ör. 2026-12-10")
    parser.add_argument("--out", help="raporun yazılacağı JSON dosyası (verilmezse ekrana yazılır)")
    args = parser.parse_args(argv)

    if not Path(args.db).exists():
        print(f"Kuyruk veritabanı bulunamadı: {args.db}", file=sys.stderr)
        return 2
    store = Store(args.db)
    try:
        report = build_report(store, BitcoinRPC.from_env(), since=args.since, until=args.until)
    except KeyError as e:
        print(f"RPC ayarı eksik: {e.args[0]} (.env dosyasına bakın)", file=sys.stderr)
        return 2
    except (RpcError, OSError) as e:
        print(f"Bitcoin node'una ulaşılamadı ya da hata verdi: {e}", file=sys.stderr)
        return 1
    finally:
        store.close()

    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
        print(f"Rapor yazıldı: {args.out}")
    else:
        print(text)
    o1, o6 = report["o1"], report["o6Chain"]
    o1_text = "ölçülecek not yok" if o1["value"] is None else f"%{o1['value'] * 100:.1f} ({o1['onTime']}/{o1['measured']})"
    print(f"O1: {o1_text}, açık: {o1['open']} · O6 zincir: {o6['value']} ({o6['transactions']} işlem)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
