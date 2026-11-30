# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S2, S6, S7
# contract: 02#4 np:Proof, np:DailyTimestamp, np:hasProof; 02#6 proof dosyası
# depends:  register.sync_proofs, register.pool, tests/vectors (Burak)
# status:   wip
"""Proof eşitleme ve kopya havuzu testleri (ARD-6).

Kabul ölçütü: sunucu yeniden başlayınca önceki notlar kopya denetiminde; anchor.daily + sync_proofs sonrası
proofStatus proven. Geçerli proof için Burak'ın ortak test vektörleri (tests/vectors/sample_note.txt ve
sample_proof.json) kullanılır: proof gerçekten o dosyanın hash'ine ve Merkle path'ine bağlıdır.
"""

from __future__ import annotations

import gc
import io
import json
import pathlib

import pytest
from fastapi.testclient import TestClient

from core.ns import NAMESPACE, note_iri, proof_iri
from register import state, sync_proofs
from register.app import app

from .test_preview import NOTE
from .test_register import _account, _confirm, _preview, llm  # noqa: F401  (llm: autouse fixture)

VECTORS = pathlib.Path(__file__).resolve().parents[1] / "vectors"
SAMPLE_NOTE = (VECTORS / "sample_note.txt").read_bytes()
SAMPLE_PROOF = json.loads((VECTORS / "sample_proof.json").read_text(encoding="utf-8"))
SAMPLE_HASH = SAMPLE_PROOF["noteHash"]


def _register_sample(client) -> str:
    token = _account(client)
    files = {"file": ("sample_note.txt", io.BytesIO(SAMPLE_NOTE), "text/plain")}
    preview = client.post("/api/notes/preview", files=files, headers={"X-NoteProof-Token": token}).json()
    response = _confirm(client, token, preview["previewToken"])
    assert response.status_code == 201, response.text
    assert response.json()["noteHash"] == SAMPLE_HASH
    return SAMPLE_HASH


def _write_proof(data_dir: pathlib.Path, proof: dict, name: str | None = None) -> pathlib.Path:
    folder = data_dir / "proofs"
    folder.mkdir(exist_ok=True)
    path = folder / f"{name or proof['noteHash']}.json"
    path.write_text(json.dumps(proof), encoding="utf-8")
    return path


def _objects(subject_iri: str, predicate: str) -> list[str]:
    import pyoxigraph

    quads = state.graph_store().quads_for_pattern(pyoxigraph.NamedNode(subject_iri),
                                                  pyoxigraph.NamedNode(predicate), None)
    return sorted(q.object.value for q in quads)


def _search_status(client, note_hash: str) -> str:
    results = client.get("/api/search", params={"course": "Course_SEN0401"}).json()["results"]
    return next(r["proofStatus"] for r in results if r["noteHash"] == note_hash)


# --- Kabul ölçütü: anchor.daily + sync_proofs sonrası proven ------------------------------------------

def test_s7_acceptance_synced_proof_makes_the_note_proven(client, data_dir):
    note_hash = _register_sample(client)
    _write_proof(data_dir, SAMPLE_PROOF)  # anchor.daily'nin yazacağı dosya

    result = sync_proofs.sync_proofs(state.graph_store())

    assert result.synced == [note_hash] and not result.failed
    note = note_iri(note_hash)
    assert _objects(note, f"{NAMESPACE}status") == ["timestamped"]  # "registered" kalmadı
    assert _objects(note, f"{NAMESPACE}hasProof") == [proof_iri(note_hash)]
    assert _objects(proof_iri(note_hash), f"{NAMESPACE}txid") == [SAMPLE_PROOF["txid"]]
    ts = f"{NAMESPACE}timestamp/{SAMPLE_PROOF['txid']}"
    assert _objects(ts, "http://www.w3.org/1999/02/22-rdf-syntax-ns#type") == [f"{NAMESPACE}DailyTimestamp"]
    assert _objects(ts, f"{NAMESPACE}merkleRoot") == [SAMPLE_PROOF["merkleRoot"]]
    # Arama (Erdener) ve not kartı (ARD-5) aynı notu artık "Kanıtlandı" gösterir; proof uç noktası dosyayı verir.
    assert _search_status(client, note_hash) == "proven"
    assert client.get(f"/api/notes/{note_hash}").json()["proofStatus"] == "proven"
    assert client.get(f"/api/notes/{note_hash}/proof").json()["txid"] == SAMPLE_PROOF["txid"]


def test_sync_is_idempotent(client, data_dir):
    _register_sample(client)
    _write_proof(data_dir, SAMPLE_PROOF)
    sync_proofs.sync_proofs(state.graph_store())
    before = len(list(state.graph_store().quads_for_pattern(None, None, None)))

    again = sync_proofs.sync_proofs(state.graph_store())

    assert again.synced == [] and again.already == [SAMPLE_HASH]
    assert len(list(state.graph_store().quads_for_pattern(None, None, None))) == before


def test_no_proof_folder_means_nothing_to_do(client):
    result = sync_proofs.sync_proofs(state.graph_store())
    assert (result.synced, result.already, result.failed) == ([], [], [])


# --- Geçersiz proof'lar grafiğe işlenmez ----------------------------------------------------------------

def _assert_rejected(client, data_dir, proof: dict, name: str | None = None) -> str:
    _write_proof(data_dir, proof, name)
    result = sync_proofs.sync_proofs(state.graph_store())
    assert result.synced == []
    assert len(result.failed) == 1
    assert _objects(note_iri(SAMPLE_HASH), f"{NAMESPACE}hasProof") == []
    assert _objects(note_iri(SAMPLE_HASH), f"{NAMESPACE}status") == ["registered"]
    return result.failed[0][1]


def test_proof_with_wrong_merkle_root_is_rejected(client, data_dir):
    _register_sample(client)
    reason = _assert_rejected(client, data_dir, {**SAMPLE_PROOF, "merkleRoot": "0" * 64})
    assert "doğrulanmadı" in reason


def test_mainnet_proof_is_rejected(client, data_dir):
    _register_sample(client)
    assert "ağ" in _assert_rejected(client, data_dir, {**SAMPLE_PROOF, "network": "main"})


def test_proof_file_name_must_match_note_hash(client, data_dir):
    _register_sample(client)
    assert "dosya adı" in _assert_rejected(client, data_dir, SAMPLE_PROOF, name="a" * 64)


def test_proof_with_missing_fields_is_rejected(client, data_dir):
    _register_sample(client)
    broken = {k: v for k, v in SAMPLE_PROOF.items() if k != "txid"}
    assert "txid" in _assert_rejected(client, data_dir, broken)


def test_proof_of_unregistered_note_is_rejected(client, data_dir):
    _write_proof(data_dir, SAMPLE_PROOF)  # not hiç kaydedilmedi
    result = sync_proofs.sync_proofs(state.graph_store())
    assert result.synced == [] and "kayıtlı değil" in result.failed[0][1]


def test_unreadable_proof_is_rejected(client, data_dir):
    _register_sample(client)
    (data_dir / "proofs").mkdir()
    (data_dir / "proofs" / f"{SAMPLE_HASH}.json").write_text("{bozuk", encoding="utf-8")
    result = sync_proofs.sync_proofs(state.graph_store())
    assert result.synced == [] and "okunamadı" in result.failed[0][1]


# --- Sunucu ve komut satırı ----------------------------------------------------------------------------

def test_server_startup_syncs_proofs(client, data_dir):
    note_hash = _register_sample(client)
    _write_proof(data_dir, SAMPLE_PROOF)
    with TestClient(app) as running:  # "with" açılış işlerini (lifespan) çalıştırır
        assert _search_status(running, note_hash) == "proven"


def test_cli_syncs_when_the_server_is_stopped(client, data_dir, capsys):
    _register_sample(client)
    _write_proof(data_dir, SAMPLE_PROOF)
    state.reset()  # sunucu kapandı: depo kilidi bırakılır
    gc.collect()

    assert sync_proofs.main([]) == 0
    assert "Bağlanan: 1" in capsys.readouterr().out
    gc.collect()
    assert _objects(note_iri(SAMPLE_HASH), f"{NAMESPACE}status") == ["timestamped"]


def test_cli_reports_rejected_proofs_with_exit_code_1(client, data_dir, capsys):
    _register_sample(client)
    _write_proof(data_dir, {**SAMPLE_PROOF, "merkleRoot": "0" * 64})
    state.reset()
    gc.collect()
    assert sync_proofs.main([]) == 1
    assert "atlandı" in capsys.readouterr().out


# --- Kabul ölçütü: yeniden başlayınca önceki notlar kopya denetiminde -----------------------------------

def test_s6_copy_pool_is_rebuilt_from_the_graph_after_restart(client):
    first = _account(client, "kuzgun")
    earlier = _confirm(client, first, _preview(client, first)["previewToken"]).json()["noteHash"]

    state.reset()  # sunucu yeniden başladı: bellekteki havuz gitti, grafik ve data/ duruyor
    gc.collect()

    second = _account(client, "mavi_kalem")
    preview = _preview(client, second, NOTE.replace(b"madencilere", b"madencilere hemen"))
    warnings = preview["copyWarnings"]
    assert [w["earlierNoteHash"] for w in warnings] == [earlier]
    assert warnings[0]["earlierAuthor"] == "kuzgun"
    assert warnings[0]["earlierRegisteredAt"].endswith("Z")


def test_note_without_text_file_is_skipped_in_the_pool(client, data_dir):
    token = _account(client)
    note_hash = _confirm(client, token, _preview(client, token)["previewToken"]).json()["noteHash"]
    (data_dir / "text" / f"{note_hash}.txt").unlink()
    state.reset()
    gc.collect()
    assert len(state.copy_checker()._notes) == 0
