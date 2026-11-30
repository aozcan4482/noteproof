# NOTEPROOF-FILE
# module:   anchor
# owner:    burak           second: arda
# story:    S2
# contract: 02#5.5 günlük iş, 02#8 NOTEPROOF_RPC_*
# depends:  -
# status:   stable
"""Günlük işin işletim durumları (BRK-7): proof dosyalarının atomik yazımı ve hata çıkış kodları.

İşletim kılavuzundaki (docs/ops/daily.md) durumların sahte node'la denenen kısmı: node kapalı, bakiye bitti,
ayar eksik. Hepsinde iş açık bir mesaj ve çıkış koduyla durur; yarıda kalan batch bir sonraki çalışmada devam eder.
"""

from __future__ import annotations

import hashlib
import json
import urllib.error

import pytest

from anchor import daily
from anchor.rpc import RpcError
from anchor.store import Store

from .fake_rpc import FakeRPC

HASHES = [hashlib.sha256(f"Ders notu {i}".encode()).hexdigest() for i in range(3)]


@pytest.fixture
def data(tmp_path, monkeypatch):
    """Veri klasörü tmp_path; kuyrukta üç not var."""
    monkeypatch.setenv("NOTEPROOF_DATA_DIR", str(tmp_path))
    store = Store(str(tmp_path / "noteproof.sqlite"))
    for h in HASHES:
        store.enqueue(h)
    store.close()
    return tmp_path


def _use(monkeypatch, rpc) -> None:
    monkeypatch.setattr(daily.BitcoinRPC, "from_env", classmethod(lambda cls: rpc))


# --- Proof dosyaları atomik yazılır ---------------------------------------------------------------------

def test_proofs_are_complete_json_and_leave_no_temp_files(tmp_path):
    store = Store(str(tmp_path / "q.sqlite"))
    for h in HASHES:
        store.enqueue(h)
    rpc = FakeRPC()
    daily.run_daily(store, rpc, tmp_path / "proofs", sleep=lambda _: None, before_poll=rpc.mine)
    store.close()

    names = sorted(p.name for p in (tmp_path / "proofs").iterdir())
    assert names == sorted(f"{h}.json" for h in HASHES)  # geçici dosya kalmadı
    for h in HASHES:
        assert json.loads((tmp_path / "proofs" / f"{h}.json").read_text(encoding="utf-8"))["noteHash"] == h


def test_interrupted_write_never_leaves_a_half_proof(tmp_path, monkeypatch):
    # Yerine koyma adımı başarısız olursa (ör. disk doldu) okuyucu yarım bir <hash>.json görmemeli:
    # register.sync_proofs (Arda) yalnızca *.json dosyalarını okur.
    def broken_replace(src, dst):
        raise OSError("disk dolu")

    monkeypatch.setattr(daily.os, "replace", broken_replace)
    target = tmp_path / f"{HASHES[0]}.json"
    with pytest.raises(OSError):
        daily._write_atomic(target, json.dumps({"noteHash": HASHES[0]}))
    assert not target.exists()
    assert list(tmp_path.glob("*.json")) == []


# --- Hata çıkış kodları (kılavuzdaki durumlar) ----------------------------------------------------------

class _DownRPC:
    """Kapalı node: her çağrı bağlantı hatası verir (urllib'in URLError'ı)."""

    def call(self, method, *params):
        raise urllib.error.URLError(ConnectionRefusedError(61, "Connection refused"))


class _BrokeRPC(FakeRPC):
    """Bakiyesi bitmiş cüzdan: fundrawtransaction'ın gerçek Bitcoin Core hatası (regtest'te boş cüzdanla alındı)."""

    def _fundrawtransaction(self, raw, options):
        raise RpcError(-4, "The total exceeds your balance when the 0.0000108 transaction fee is included.")


@pytest.mark.parametrize("code, message, expected", [
    (-6, "Insufficient funds", True),
    (-4, "The total exceeds your balance when the 0.0000108 transaction fee is included.", True),
    (-4, "Fee estimation failed. Fallbackfee is disabled.", False),  # BRK-5'te görülen başka bir -4
    (-26, "min relay fee not met", False),
])
def test_out_of_funds_is_recognised_only_for_balance_errors(code, message, expected):
    assert daily.is_out_of_funds(RpcError(code, message)) is expected


def test_node_down_exits_1_with_a_hint_and_keeps_the_queue(data, monkeypatch, capsys):
    _use(monkeypatch, _DownRPC())
    assert daily.main(["--poll", "0"]) == 1
    assert "Node açık mı?" in capsys.readouterr().out
    store = Store(str(data / "noteproof.sqlite"))
    assert sorted(store.pending_hashes()) == sorted(HASHES)  # hiçbir şey kaybolmadı
    store.close()


def test_empty_wallet_exits_1_and_the_batch_resumes_after_funding(data, monkeypatch, capsys):
    _use(monkeypatch, _BrokeRPC())
    assert daily.main(["--poll", "0"]) == 1
    assert "faucet" in capsys.readouterr().out
    store = Store(str(data / "noteproof.sqlite"))
    (left,) = store.unfinished_batches()
    assert left.status == "built" and left.txids == []  # işlem hiç gönderilmedi
    store.close()

    # Coin geldi: ertesi çalışma aynı batch'i bitirir, kuyruktaki notlar için yeni batch açılmaz.
    rpc = FakeRPC(confirm_after=0)  # gönderildiği blokta onaylanır; beklemede blok üretmeye gerek yok
    _use(monkeypatch, rpc)
    assert daily.main(["--poll", "0"]) == 0
    assert rpc.calls.count("sendrawtransaction") == 1
    assert sorted(p.stem for p in (data / "proofs").glob("*.json")) == sorted(HASHES)


def test_missing_rpc_settings_exit_2(data, monkeypatch, capsys):
    for name in ("NOTEPROOF_RPC_USER", "NOTEPROOF_RPC_PASSWORD"):
        monkeypatch.delenv(name, raising=False)
    assert daily.main([]) == 2
    assert "NOTEPROOF_RPC_USER" in capsys.readouterr().out
