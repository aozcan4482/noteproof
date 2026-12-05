# NOTEPROOF-FILE
# module:   anchor
# owner:    burak           second: arda
# story:    S1, S2
# contract: -
# depends:  -
# status:   stable
"""report.py testleri: O1 ve O6 (zincir) ölçümü, sahte node ile (bitcoind gerekmez)."""

import hashlib
import json
from datetime import datetime, timedelta, timezone

import pytest

from anchor import daily, report
from anchor.store import Store

from .fake_rpc import FakeRPC

# Sahte node'da 201. bloğun zamanı (fake_rpc: 1_700_000_000 + yükseklik * 600)
BLOCK_201 = datetime.fromtimestamp(1_700_000_000 + 201 * 600, timezone.utc)


def h(i):
    return hashlib.sha256(f"not {i}".encode()).hexdigest()


def iso(t):
    return t.isoformat(timespec="seconds")


@pytest.fixture
def store(tmp_path):
    s = Store(str(tmp_path / "q.sqlite"))
    yield s
    s.close()


def anchor(store, rpc, tmp_path):
    """Kuyruktaki notları sahte node'da bir bloğa yazar (blok 201)."""
    return daily.run_daily(store, rpc, tmp_path / "proofs", day="2026-12-05",
                           sleep=lambda _: None, before_poll=rpc.mine)


def test_notes_anchored_within_24_hours_give_o1_100_and_o6_0(store, tmp_path):
    rpc = FakeRPC()
    for i in range(5):
        store.enqueue(h(i), iso(BLOCK_201 - timedelta(hours=2 + i)))
    anchor(store, rpc, tmp_path)

    r = report.build_report(store, rpc, now=BLOCK_201 + timedelta(hours=1))

    assert r["network"] == "regtest"
    assert r["o1"]["value"] == 1.0 and r["o1"]["met"] is True
    assert r["o1"]["onTime"] == r["o1"]["measured"] == 5
    assert r["o6Chain"] == {**r["o6Chain"], "value": 0, "met": True, "transactions": 1, "opReturnOutputs": 1}
    assert {d["status"] for d in r["o1"]["details"]} == {"on_time"}


def test_note_anchored_after_24_hours_is_late(store, tmp_path):
    rpc = FakeRPC()
    store.enqueue(h(1), iso(BLOCK_201 - timedelta(hours=3)))
    store.enqueue(h(2), iso(BLOCK_201 - timedelta(hours=25)))
    anchor(store, rpc, tmp_path)

    r = report.build_report(store, rpc, now=BLOCK_201)

    assert r["o1"]["value"] == 0.5 and r["o1"]["met"] is False
    late = [d for d in r["o1"]["details"] if d["status"] == "late"]
    assert [d["noteHash"] for d in late] == [h(2)]
    assert late[0]["delayHours"] == 25.0


def test_pending_note_is_open_before_24_hours_and_not_anchored_after(store):
    rpc = FakeRPC()
    registered = datetime(2026, 12, 5, 21, 0, tzinfo=timezone.utc)
    store.enqueue(h(1), iso(registered))

    early = report.build_report(store, rpc, now=registered + timedelta(hours=5))
    assert early["o1"]["open"] == 1 and early["o1"]["measured"] == 0
    assert early["o1"]["value"] is None  # ölçülecek not yok; %0 değil

    later = report.build_report(store, rpc, now=registered + timedelta(hours=25))
    assert later["o1"]["notAnchored"] == 1 and later["o1"]["value"] == 0.0


def test_broken_path_or_missing_transaction_is_invalid(store, tmp_path):
    rpc = FakeRPC()
    for i in range(3):
        store.enqueue(h(i), iso(BLOCK_201 - timedelta(hours=1)))
    [batch] = anchor(store, rpc, tmp_path)

    # 1) Bir notun path'ini boz: köke ulaşmamalı
    with store.conn:
        store.conn.execute("UPDATE queue SET merkle_path = '[]' WHERE note_hash = ?", (h(0),))
    r = report.build_report(store, rpc, now=BLOCK_201)
    statuses = {d["noteHash"]: d["status"] for d in r["o1"]["details"]}
    assert statuses == {h(0): "invalid", h(1): "on_time", h(2): "on_time"}

    # 2) İşlem kayıtlı blokta yoksa (ör. blok yeniden düzenlendi) bütün batch geçersiz
    with store.conn:
        store.conn.execute("UPDATE batches SET block_hash = ? WHERE id = ?", ("00" * 32, batch.id))
    r = report.build_report(store, rpc, now=BLOCK_201)
    assert r["o1"]["invalid"] == 3 and r["o1"]["onTime"] == 0
    assert "bulunamadı" in r["o1"]["details"][1]["reason"]


def test_op_return_with_extra_data_is_counted_in_o6(store, tmp_path):
    rpc = FakeRPC()
    store.enqueue(h(1), iso(BLOCK_201 - timedelta(hours=1)))
    [batch] = anchor(store, rpc, tmp_path)

    # Zincirdeki işleme 32 byte dışı veri taşıyan ikinci bir OP_RETURN eklenmiş gibi yap
    tx = rpc.txs[batch.txid]
    raw = json.loads(tx["hex"])
    raw["outputs"].append({"data": b"Ali Veli 2200001".hex()})
    tx["hex"] = json.dumps(raw)

    r = report.build_report(store, rpc, now=BLOCK_201)
    assert r["o6Chain"]["value"] == 1 and r["o6Chain"]["met"] is False
    assert r["o6Chain"]["opReturnOutputs"] == 2
    assert r["o1"]["onTime"] == 1  # kök hâlâ zincirde; O1'i etkilemez


def test_window_filters_by_registration_time_across_time_formats(store, tmp_path):
    rpc = FakeRPC()
    # Kuyrukta iki biçim de var: Store "+00:00", kayıt servisi "Z" yazıyor
    store.enqueue(h(1), "2026-12-04T23:59:59+00:00")
    store.enqueue(h(2), "2026-12-05T00:00:00Z")
    store.enqueue(h(3), "2026-12-09T23:59:59Z")
    store.enqueue(h(4), "2026-12-10T00:00:00+00:00")

    r = report.build_report(store, rpc, since=report.parse_time("2026-12-05"),
                            until=report.parse_time("2026-12-10"),
                            now=datetime(2026, 12, 10, 1, tzinfo=timezone.utc))

    assert [d["noteHash"] for d in r["o1"]["details"]] == [h(2), h(3)]
    assert r["window"] == {"since": "2026-12-05T00:00:00Z", "until": "2026-12-10T00:00:00Z"}


def test_report_refuses_mainnet(store):
    with pytest.raises(RuntimeError):
        report.build_report(store, FakeRPC(chain="main"))


def test_main_writes_json_file(store, tmp_path, monkeypatch, capsys):
    rpc = FakeRPC()
    store.enqueue(h(1), iso(BLOCK_201 - timedelta(hours=1)))
    anchor(store, rpc, tmp_path)
    db = store.conn.execute("PRAGMA database_list").fetchone()["file"]
    monkeypatch.setattr(report.BitcoinRPC, "from_env", classmethod(lambda cls: rpc))

    out = tmp_path / "report.json"
    assert report.main(["--db", db, "--out", str(out)]) == 0

    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["o1"]["onTime"] == 1 and data["o6Chain"]["value"] == 0
    assert "O1: %100.0 (1/1)" in capsys.readouterr().err


def test_main_reports_missing_database(tmp_path, capsys):
    assert report.main(["--db", str(tmp_path / "yok.sqlite")]) == 2
    assert "bulunamadı" in capsys.readouterr().err
