# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S1, S6
# contract: 02#2 data/ düzeni, 02#3 IRI şeması, 02#4 veri modeli
# depends:  register.app.app, register.remove, register.sync_proofs
# status:   stable
"""Bildirilen notun kaldırılması (ARD-8'in kaldırma kısmı).

Kabul ölçütü: kaldırılan notun dosyası, metni ve üçlüleri silinir, zincirdeki kök etkilenmez. Zaman damgası
almamış (kuyrukta bekleyen) not reddedilir; yoksa o gece günlük işe girer ve proof dosyası geri gelirdi.
"""

from __future__ import annotations

import gc

import pyoxigraph
import pytest

from core.ns import NAMESPACE, note_iri
from register import remove, state, sync_proofs

from .conftest import assert_error
from .test_preview import NOTE
from .test_register import _account, _confirm, _preview, llm  # noqa: F401  (llm: autouse fixture)
from .test_sync import SAMPLE_HASH, SAMPLE_PROOF, _register_sample, _write_proof

OTHER = "Anahtarlar ve adresler: bir adres açık anahtarın özetidir; özel anahtar paylaşılmaz.".encode()


def _register(client, token, data=NOTE) -> str:
    response = _confirm(client, token, _preview(client, token, data)["previewToken"])
    assert response.status_code == 201, response.text
    return response.json()["noteHash"]


def _mark_timestamped(note_hash: str) -> None:
    """sync_proofs'un sonucu elle konur: notun proof'u grafiğe bağlı."""
    state.graph_store().add(pyoxigraph.Quad(pyoxigraph.NamedNode(note_iri(note_hash)),
                                            pyoxigraph.NamedNode(f"{NAMESPACE}hasProof"),
                                            pyoxigraph.NamedNode(f"{NAMESPACE}proof/{note_hash}")))


def _quad_count() -> int:
    return len(list(state.graph_store().quads_for_pattern(None, None, None)))


def test_removal_deletes_file_text_and_triples(client, data_dir):
    token = _account(client)
    keep = _register(client, token, OTHER)
    gone = _register(client, token)
    _mark_timestamped(gone)
    queue_db = (data_dir / "noteproof.sqlite").read_bytes()

    plan = remove.plan_removal(state.graph_store(), gone)
    remove.apply_removal(state.graph_store(), plan)

    note = pyoxigraph.NamedNode(note_iri(gone))
    assert not list(state.graph_store().quads_for_pattern(note, None, None))
    assert not list(state.graph_store().quads_for_pattern(None, None, note))
    assert not list((data_dir / "notes").glob(f"{gone}.*"))
    assert not (data_dir / "text" / f"{gone}.txt").exists()
    assert_error(client.get(f"/api/notes/{gone}"), 404, "not_found")
    assert gone not in {r["noteHash"] for r in client.get("/api/search").json()["results"]}
    # Diğer not ve zaman damgası kuyruğu (zincire giden kök) etkilenmez.
    assert client.get(f"/api/notes/{keep}").status_code == 200
    assert (data_dir / "noteproof.sqlite").read_bytes() == queue_db


def test_note_waiting_in_the_queue_is_refused_and_nothing_changes(client, data_dir):
    note_hash = _register(client, _account(client))
    before = _quad_count()
    with pytest.raises(remove.NotYetTimestamped, match="yeniden çalıştırın"):
        remove.plan_removal(state.graph_store(), note_hash)
    assert _quad_count() == before
    assert list((data_dir / "notes").glob(f"{note_hash}.*"))


def test_removal_of_a_timestamped_note_removes_its_proof_and_sync_does_not_relink(client, data_dir):
    note_hash = _register_sample(client)
    _write_proof(data_dir, SAMPLE_PROOF)
    sync_proofs.sync_proofs(state.graph_store())

    remove.apply_removal(state.graph_store(), remove.plan_removal(state.graph_store(), note_hash))

    assert not (data_dir / "proofs" / f"{SAMPLE_HASH}.json").exists()
    result = sync_proofs.sync_proofs(state.graph_store())
    assert (result.synced, result.failed) == ([], [])
    # Aynı işlemin günlük timestamp düğümü (başka notların da bloğu) yerinde kalır.
    ts = pyoxigraph.NamedNode(f"{NAMESPACE}timestamp/{SAMPLE_PROOF['txid']}")
    assert list(state.graph_store().quads_for_pattern(ts, None, None))


def test_removal_drops_copy_warnings_that_point_to_the_note(client):
    earlier = _register(client, _account(client, "kuzgun"))
    later = _register(client, _account(client, "mavi_kalem"), NOTE.replace(b"madencilere", b"madencilere hemen"))
    assert client.get(f"/api/notes/{later}").json()["possibleCopyOf"] == earlier
    _mark_timestamped(earlier)

    remove.apply_removal(state.graph_store(), remove.plan_removal(state.graph_store(), earlier))

    assert client.get(f"/api/notes/{later}").json()["possibleCopyOf"] is None


def test_cli_shows_the_plan_without_yes_and_removes_with_yes(client, data_dir, capsys):
    note_hash = _register(client, _account(client))
    _mark_timestamped(note_hash)
    state.reset()  # sunucu kapalı: depo kilidi bırakılır
    gc.collect()

    assert remove.main([note_hash]) == 0
    out = capsys.readouterr().out
    assert "Hiçbir şey silinmedi" in out
    assert list((data_dir / "notes").glob(f"{note_hash}.*"))

    gc.collect()
    assert remove.main([note_hash, "--yes"]) == 0
    assert "Kaldırıldı" in capsys.readouterr().out
    assert not list((data_dir / "notes").glob(f"{note_hash}.*"))


def test_cli_note_in_the_queue_exits_with_3(client, data_dir, capsys):
    note_hash = _register(client, _account(client))
    state.reset()
    gc.collect()
    assert remove.main([note_hash, "--yes"]) == 3
    assert "zaman damgası almadı" in capsys.readouterr().err
    assert list((data_dir / "notes").glob(f"{note_hash}.*"))


def test_cli_unknown_note_exits_with_1(client, capsys):
    state.reset()
    gc.collect()
    assert remove.main(["a" * 64]) == 1
    assert "bulunamadı" in capsys.readouterr().err
