# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S5, S6, S7
# contract: 02#7 GET /api/vocabulary, GET /api/notes/{hash}, GET /api/notes/{hash}/proof
# depends:  register.app.app
# status:   wip
"""Okuma uç noktalarının testleri (ARD-5).

Kabul ölçütü: yanıtlar 02 bölüm 7 biçiminde; proof yokken 404 proof_pending. Okuma uç noktaları kimlik istemez.
"""

from __future__ import annotations

import json

import pytest

from core.ns import NAMESPACE, note_iri
from register import state

from .conftest import assert_error
from .test_preview import NOTE
from .test_register import _account, _confirm, _preview, llm  # noqa: F401  (llm: autouse fixture)

CARD_KEYS = {"noteHash", "title", "course", "topics", "summary", "author", "registeredAt", "proofStatus",
             "possibleCopyOf"}


def _register(client, pseudonym="mavi_kalem", data=NOTE) -> str:
    token = _account(client, pseudonym)
    response = _confirm(client, token, _preview(client, token, data)["previewToken"])
    assert response.status_code == 201, response.text
    return response.json()["noteHash"]


# --- GET /api/vocabulary ------------------------------------------------------------------------------

def test_vocabulary_lists_courses_and_topics_with_labels(client):
    response = client.get("/api/vocabulary")  # token yok: okuma uç noktası
    assert response.status_code == 200
    courses = response.json()["courses"]
    sen = next(c for c in courses if c["id"] == "Course_SEN0401")
    assert set(sen) == {"id", "labelTr", "labelEn", "topics"}
    assert sen["labelTr"] and sen["labelEn"]
    fees = next(t for t in sen["topics"] if t["id"] == "Topic_TransactionFees")
    assert set(fees) == {"id", "labelTr", "labelEn", "broader"}
    # Alt konular da listede ve üst konuya bağlı (S5 arayüzü ağacı buradan kurar).
    fee_rate = next(t for t in sen["topics"] if t["id"] == "Topic_FeeRate")
    assert fee_rate["broader"] == "Topic_TransactionFees"


# --- GET /api/notes/{hash} ----------------------------------------------------------------------------

def test_note_card_has_the_contract_fields(client):
    note_hash = _register(client)
    response = client.get(f"/api/notes/{note_hash}")
    assert response.status_code == 200
    card = response.json()
    assert set(card) == CARD_KEYS
    assert card["noteHash"] == note_hash
    assert card["title"] == "İşlem ücretleri"
    assert card["course"] == "Course_SEN0401"
    assert card["topics"] == ["Topic_TransactionFees"]
    assert card["summary"]
    assert card["author"] == "mavi_kalem"
    assert card["registeredAt"].endswith("Z")
    assert card["proofStatus"] == "pending"
    assert card["possibleCopyOf"] is None


def test_s6_note_card_points_to_the_earlier_note(client):
    earlier = _register(client, "kuzgun")
    later = _register(client, "mavi_kalem", NOTE.replace(b"madencilere", b"madencilere hemen"))
    assert client.get(f"/api/notes/{later}").json()["possibleCopyOf"] == earlier
    assert client.get(f"/api/notes/{earlier}").json()["possibleCopyOf"] is None


def test_note_card_is_proven_after_proof_sync(client):
    import pyoxigraph

    note_hash = _register(client)
    # ARD-6 (sync_proofs) ekleyecek üçlü elle konur.
    state.graph_store().add(pyoxigraph.Quad(
        pyoxigraph.NamedNode(note_iri(note_hash)), pyoxigraph.NamedNode(f"{NAMESPACE}hasProof"),
        pyoxigraph.NamedNode(f"{NAMESPACE}proof/{note_hash}"),
    ))
    assert client.get(f"/api/notes/{note_hash}").json()["proofStatus"] == "proven"


@pytest.mark.parametrize("bad", ["a" * 64, "A" * 64, "abc", "preview", "..%2F..%2Fetc"])
def test_unknown_or_invalid_note_is_404(client, bad):
    assert_error(client.get(f"/api/notes/{bad}"), 404, "not_found")


# --- GET /api/notes/{hash}/proof ----------------------------------------------------------------------

def test_proof_is_pending_until_the_daily_timestamp(client):
    note_hash = _register(client)
    assert_error(client.get(f"/api/notes/{note_hash}/proof"), 404, "proof_pending")


def test_proof_file_is_returned_as_is(client, data_dir):
    note_hash = _register(client)
    proof = {
        "@context": {"@vocab": NAMESPACE}, "@type": "Proof", "@id": f"{NAMESPACE}proof/{note_hash}",
        "noteHash": note_hash, "hashAlgorithm": "SHA-256", "leafPrefix": "00", "nodePrefix": "01",
        "merklePath": [], "merkleRoot": note_hash, "network": "regtest", "txid": "b" * 64,
        "blockHeight": 101, "blockHash": "c" * 64, "blockTime": "2026-11-28T20:00:00+00:00",
    }
    (data_dir / "proofs").mkdir()
    (data_dir / "proofs" / f"{note_hash}.json").write_text(json.dumps(proof), encoding="utf-8")

    response = client.get(f"/api/notes/{note_hash}/proof")
    assert response.status_code == 200
    assert response.json() == proof


def test_proof_of_unknown_note_is_404_not_found(client):
    assert_error(client.get(f"/api/notes/{'a' * 64}/proof"), 404, "not_found")


def _card_and_search_item(client, note_hash: str) -> tuple[dict, dict]:
    card = client.get(f"/api/notes/{note_hash}").json()
    results = client.get("/api/search", params={"course": "Course_SEN0401", "topic": "Topic_Transactions"}).json()
    assert [r["noteHash"] for r in results["results"]] == [note_hash]
    return card, results["results"][0]


@pytest.mark.parametrize("proof_written", [False, True])
def test_s5_note_card_matches_the_search_result_item(client, data_dir, proof_written):
    # 02 bölüm 7: GET /api/notes/{hash} yanıtı /api/search sonucundaki öğeyle aynı. Arama (Erdener,
    # search.router) üst konuyu arayınca alt konudaki notu da bulur; iki uç noktanın kartı birebir aynı olmalı,
    # anchor.daily proof dosyasını yazdıktan sonra ve eşitleme (ARD-6) çalışmadan önce de (#80 review'u).
    note_hash = _register(client)
    if proof_written:
        (data_dir / "proofs").mkdir()
        (data_dir / "proofs" / f"{note_hash}.json").write_text("{}", encoding="utf-8")
    card, item = _card_and_search_item(client, note_hash)
    assert card == item
    assert card["proofStatus"] == ("proven" if proof_written else "pending")


def test_read_endpoints_need_no_token(client):
    note_hash = _register(client)
    for path in ("/api/vocabulary", f"/api/notes/{note_hash}"):
        assert client.get(path).status_code == 200
