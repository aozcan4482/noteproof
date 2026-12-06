# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S1, S2, S5, S6, S7
# contract: 02#7 /api, 02#5.5 anchor.store.Store, anchor.proof, 02#6 proof dosyası
# depends:  register.app.app, register.sync_proofs.sync_proofs, anchor.daily.run_daily, anchor.proof (Burak)
# status:   stable
"""Entegrasyon (ARD-7, P08): Faz 2 çıkış kapısı gerçek bir Bitcoin Core regtest node'uyla.

Akış (05 Faz 2): yükle → öner → onayla → kuyruğa al → damgala (anchor.daily, gerçek regtest işlemi) →
proof eşitleme (ARD-6) → proof sayfasının yaptığı kontroller (hash, Merkle path, zincirdeki işlem); ayrıca konu
araması alt konuları bulur ve sunucu yeniden başlayınca kopya havuzu korunur.

Burada sahte olan yalnızca dil modelidir (FakeLLM, 03 bölüm 8). Bitcoin node'u gerçektir: bitcoind kurulu
değilse test atlanır; CI'da bitcoind kurulu olduğu için orada atlanmadan çalışır (ci.yml, BRK-2). Uçtan uca
testlerin sahte node'lu sürümü Emine'nindir (tests/e2e/); bu dosya aynı zinciri gerçek node'la kapatır.
"""

from __future__ import annotations

import gc
import io
import shutil
import socket
import subprocess
import time

import pytest

from anchor import daily, proof
from anchor.rpc import BitcoinRPC, RpcError
from anchor.store import Store
from core.hashing import sha256_hex
from register import state, sync_proofs
from register.app import app

from .test_preview import NOTE, FakeLLM, S3_ANSWER

pytestmark = [
    pytest.mark.regtest,
    pytest.mark.skipif(shutil.which("bitcoind") is None, reason="bitcoind kurulu değil"),
]

# Aynı gün kaydedilen üç not; ikincisi birincinin neredeyse aynısı (S6), üçüncüsü bambaşka.
NOTES = {
    "kuzgun": NOTE,
    "mavi_kalem": NOTE.replace(b"madencilere", b"madencilere hemen"),
    "yesil_defter": "Ücret oranı (fee rate) sat/vB ile ölçülür; RBF ile ücret sonradan artırılabilir.".encode(),
}


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="module")
def node(tmp_path_factory):
    """Geçici bir regtest node'u; tests/anchor/test_regtest.py (Burak) ile aynı kurulum."""
    datadir = tmp_path_factory.mktemp("bitcoin")
    port = _free_port()
    proc = subprocess.Popen([
        "bitcoind", "-regtest", f"-datadir={datadir}", f"-rpcport={port}", f"-port={_free_port()}",
        "-rpcuser=test", "-rpcpassword=test", "-fallbackfee=0.0002", "-listen=0", "-printtoconsole=0",
    ])
    base = BitcoinRPC(f"http://127.0.0.1:{port}", "test", "test")
    for _ in range(100):
        try:
            base.call("getblockcount")
            break
        except (OSError, RpcError):
            time.sleep(0.2)
    else:
        proc.kill()
        pytest.fail("bitcoind açılmadı")
    base.call("createwallet", "noteproof")
    rpc = BitcoinRPC(f"http://127.0.0.1:{port}", "test", "test", wallet="noteproof")
    rpc.address = rpc.call("getnewaddress")
    rpc.call("generatetoaddress", 101, rpc.address)  # coinbase'ler harcanabilir olsun
    yield rpc
    base.call("stop")
    proc.wait(timeout=30)


@pytest.fixture
def llm():
    app.dependency_overrides[state.llm_client] = lambda: FakeLLM(S3_ANSWER)
    yield
    app.dependency_overrides.pop(state.llm_client, None)


def _register(client, pseudonym: str, data: bytes) -> dict:
    token = client.post("/api/accounts", json={"pseudonym": pseudonym}).json()["token"]
    files = {"file": (f"{pseudonym}.txt", io.BytesIO(data), "text/plain")}
    preview = client.post("/api/notes/preview", files=files, headers={"X-NoteProof-Token": token}).json()
    body = {"previewToken": preview["previewToken"], "title": f"Not ({pseudonym})", "course": "Course_SEN0401",
            "topics": ["Topic_FeeRate"], "summary": "Ücretler.", "confirmed": True}
    response = client.post("/api/notes", json=body, headers={"X-NoteProof-Token": token})
    assert response.status_code == 201, response.text
    return {"preview": preview, "registered": response.json()}


def test_s1_s2_s7_end_to_end_on_a_real_regtest_node(client, data_dir, node, llm):
    # Yükle → öner → onayla (S1, S3): üç hesap, üç not, hepsi "pending".
    results = {name: _register(client, name, data) for name, data in NOTES.items()}
    hashes = {name: r["registered"]["noteHash"] for name, r in results.items()}
    assert all(r["registered"]["proofStatus"] == "pending" for r in results.values())
    # S6: ikinci not birincinin olası kopyası olarak işaretlendi ve ona bağlandı.
    assert [w["earlierNoteHash"] for w in results["mavi_kalem"]["preview"]["copyWarnings"]] == [hashes["kuzgun"]]

    # Damgala (S2): günlük iş kuyruktaki üç notu tek bir gerçek regtest işlemine yazar.
    queue = Store(str(data_dir / "noteproof.sqlite"))
    try:
        (batch,) = daily.run_daily(queue, node, data_dir / "proofs", sleep=lambda _: None,
                                   before_poll=lambda: node.call("generatetoaddress", 1, node.address))
    finally:
        queue.close()
    assert batch.status == "confirmed" and batch.txid
    assert sorted(p.stem for p in (data_dir / "proofs").glob("*.json")) == sorted(hashes.values())

    # Proof eşitleme (ARD-6): sunucunun 5 dakikada bir yaptığı tur.
    synced = sync_proofs.sync_proofs(state.graph_store())
    assert sorted(synced.synced) == sorted(hashes.values()) and not synced.failed

    for name, note_hash in hashes.items():
        card = client.get(f"/api/notes/{note_hash}").json()
        assert card["proofStatus"] == "proven", name
        p = client.get(f"/api/notes/{note_hash}/proof").json()
        assert p["network"] == "regtest" and p["txid"] == batch.txid
        # Proof sayfasının iki kontrolü (S7): dosya + Merkle path, sonra zincirdeki işlem.
        assert proof.verify_offline(p, NOTES[name])[0]
        assert proof.verify_on_chain(p, node)[0]

    # Reddetme senaryosu (01 bölüm 7): damgadan sonra tek karakteri değişen dosya kayıtlı dosya değildir.
    p = client.get(f"/api/notes/{hashes['kuzgun']}/proof").json()
    tampered = NOTES["kuzgun"].replace(b"sat/vB", b"sat/vb", 1)
    assert tampered != NOTES["kuzgun"]
    ok, reason = proof.verify_offline(p, tampered)
    assert not ok and "kayıtlı dosya değil" in reason

    # S5: üst konu aranınca alt konudaki notlar bulunur, hepsi "Kanıtlandı".
    found = client.get("/api/search", params={"course": "Course_SEN0401", "topic": "Topic_TransactionFees"}).json()
    assert {r["noteHash"] for r in found["results"]} == set(hashes.values())
    assert {r["proofStatus"] for r in found["results"]} == {"proven"}
    assert next(r for r in found["results"] if r["noteHash"] == hashes["mavi_kalem"])["possibleCopyOf"] == \
        hashes["kuzgun"]

    # Sunucu yeniden başlar: grafik, proof'lar ve kopya havuzu korunur.
    state.reset()
    gc.collect()
    assert client.get(f"/api/notes/{hashes['kuzgun']}").json()["proofStatus"] == "proven"
    token = client.post("/api/accounts", json={"pseudonym": "kirmizi_kalem"}).json()["token"]
    files = {"file": ("kopya.txt", io.BytesIO(NOTES["kuzgun"] + b" "), "text/plain")}
    again = client.post("/api/notes/preview", files=files, headers={"X-NoteProof-Token": token}).json()
    assert hashes["kuzgun"] in {w["earlierNoteHash"] for w in again["copyWarnings"]}
    assert sha256_hex(NOTES["kuzgun"] + b" ") != hashes["kuzgun"]
