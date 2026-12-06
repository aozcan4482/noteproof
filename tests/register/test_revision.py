# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S1, S6
# contract: 02#7 POST /api/notes revisionOf (öneri), 02#3 np:status superseded, 02#4 prov:wasRevisionOf
# depends:  register.app.app, register.remove, shapes.validate.validate_note
# status:   stable
"""Revizyon ve kaldırma testleri (ARD-8).

Kabul ölçütü: revizyon testi (aynı hesabın yeni sürümü prov:wasRevisionOf ile bağlanır, eski not superseded olur);
kaldırılan notun dosyası, metni ve üçlüleri silinir, zincirdeki kök etkilenmez.
"""

from __future__ import annotations

import gc

import pytest

from core.ns import NAMESPACE, note_iri
from register import remove, state, sync_proofs
from shapes.validate import validate_note

from .conftest import assert_error
from .test_preview import NOTE
from .test_register import _account, _confirm, _note_graph, _preview, llm  # noqa: F401  (llm: autouse fixture)
from .test_sync import SAMPLE_HASH, SAMPLE_PROOF, _register_sample, _write_proof

V2 = NOTE + " Güncelleme: CPFP ile çocuk işlem ebeveynin ücretini de öder.".encode()
OTHER = "Anahtarlar ve adresler: bir adres açık anahtarın özetidir; özel anahtar paylaşılmaz.".encode()


def _status(note_hash: str) -> list[str]:
    import pyoxigraph

    quads = state.graph_store().quads_for_pattern(pyoxigraph.NamedNode(note_iri(note_hash)),
                                                  pyoxigraph.NamedNode(f"{NAMESPACE}status"), None)
    return sorted(q.object.value for q in quads)


def _quad_count() -> int:
    return len(list(state.graph_store().quads_for_pattern(None, None, None)))


def _register(client, token, data=NOTE, **overrides) -> str:
    response = _confirm(client, token, _preview(client, token, data)["previewToken"], **overrides)
    assert response.status_code == 201, response.text
    return response.json()["noteHash"]


# --- Revizyon ------------------------------------------------------------------------------------------

def test_s1_revision_links_the_new_version_and_supersedes_the_old_one(client):
    token = _account(client)
    v1 = _register(client, token)
    v2 = _register(client, token, V2, revisionOf=v1)

    g = _note_graph(v2)
    import rdflib

    prov = rdflib.Namespace("http://www.w3.org/ns/prov#")
    assert g.value(rdflib.URIRef(note_iri(v2)), prov.wasRevisionOf) == rdflib.URIRef(note_iri(v1))
    assert _status(v1) == ["superseded"]
    assert _status(v2) == ["registered"]
    assert validate_note(g).conforms  # revizyon bağı shape'leri bozmaz
    # Eski sürüm silinmez: kartı ve kaydı durur ("o tarihte bu dosya vardı" kanıtı).
    assert client.get(f"/api/notes/{v1}").status_code == 200


def test_revision_of_a_timestamped_note_keeps_its_proof(client):
    token = _account(client)
    v1 = _register(client, token)
    # ARD-6'nın sonucu elle konur: v1'in proof'u bağlı ("timestamped").
    import pyoxigraph

    state.graph_store().add(pyoxigraph.Quad(pyoxigraph.NamedNode(note_iri(v1)),
                                            pyoxigraph.NamedNode(f"{NAMESPACE}hasProof"),
                                            pyoxigraph.NamedNode(f"{NAMESPACE}proof/{v1}")))
    v2 = _register(client, token, V2, revisionOf=v1)
    assert _status(v1) == ["superseded"]
    # Eski sürümün kanıtı geçerli kalır; yeni sürüm kendi günlük damgasını bekler.
    assert client.get(f"/api/notes/{v1}").json()["proofStatus"] == "proven"
    assert client.get(f"/api/notes/{v2}").json()["proofStatus"] == "pending"


@pytest.mark.parametrize("bad", ["a" * 64, "ABC", "  "])
def test_revision_of_unknown_or_invalid_hash_is_422_and_saves_nothing(client, bad):
    token = _account(client)
    preview = _preview(client, token, V2)
    before = _quad_count()
    response = _confirm(client, token, preview["previewToken"], revisionOf=bad)
    if bad.strip():
        assert_error(response, 422, "invalid_request")
        assert _quad_count() == before
    else:
        assert response.status_code == 201  # boş revisionOf = yeni not


def test_revision_of_another_accounts_note_is_rejected(client):
    v1 = _register(client, _account(client, "kuzgun"))
    token = _account(client, "mavi_kalem")
    before = _quad_count()
    response = _confirm(client, token, _preview(client, token, V2)["previewToken"], revisionOf=v1)
    assert_error(response, 422, "invalid_request")
    assert "kendi notunun" in response.json()["error"]["message"]
    assert _quad_count() == before
    assert _status(v1) == ["registered"]


def test_superseded_note_cannot_be_revised_again(client):
    token = _account(client)
    v1 = _register(client, token)
    _register(client, token, V2, revisionOf=v1)
    third = NOTE + b" Ucuncu surum."
    response = _confirm(client, token, _preview(client, token, third)["previewToken"], revisionOf=v1)
    assert_error(response, 422, "invalid_request")


def test_failed_registration_does_not_supersede_the_old_version(client):
    token = _account(client)
    v1 = _register(client, token)
    response = _confirm(client, token, _preview(client, token, V2)["previewToken"], revisionOf=v1,
                        topics=["Topic_Uydurma"])
    assert_error(response, 422, "shape_violation")
    assert _status(v1) == ["registered"]


# --- Kaldırma ------------------------------------------------------------------------------------------

def test_removal_deletes_file_text_and_triples(client, data_dir):
    token = _account(client)
    keep = _register(client, token, OTHER)
    gone = _register(client, token)
    queue_db = (data_dir / "noteproof.sqlite").read_bytes()

    plan = remove.plan_removal(state.graph_store(), gone)
    remove.apply_removal(state.graph_store(), plan)

    import pyoxigraph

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


def test_removal_of_a_timestamped_note_removes_its_proof_and_sync_does_not_relink(client, data_dir):
    note_hash = _register_sample(client)
    _write_proof(data_dir, SAMPLE_PROOF)
    sync_proofs.sync_proofs(state.graph_store())

    remove.apply_removal(state.graph_store(), remove.plan_removal(state.graph_store(), note_hash))

    assert not (data_dir / "proofs" / f"{SAMPLE_HASH}.json").exists()
    result = sync_proofs.sync_proofs(state.graph_store())
    assert (result.synced, result.failed) == ([], [])
    # Aynı işlemin günlük timestamp düğümü (başka notların da bloğu) yerinde kalır.
    import pyoxigraph

    ts = pyoxigraph.NamedNode(f"{NAMESPACE}timestamp/{SAMPLE_PROOF['txid']}")
    assert list(state.graph_store().quads_for_pattern(ts, None, None))


def test_removal_drops_copy_warnings_that_point_to_the_note(client):
    earlier = _register(client, _account(client, "kuzgun"))
    later = _register(client, _account(client, "mavi_kalem"), NOTE.replace(b"madencilere", b"madencilere hemen"))
    assert client.get(f"/api/notes/{later}").json()["possibleCopyOf"] == earlier

    remove.apply_removal(state.graph_store(), remove.plan_removal(state.graph_store(), earlier))

    assert client.get(f"/api/notes/{later}").json()["possibleCopyOf"] is None


def test_removing_a_revision_makes_the_previous_version_current_again(client):
    token = _account(client)
    v1 = _register(client, token)
    v2 = _register(client, token, V2, revisionOf=v1)
    plan = remove.plan_removal(state.graph_store(), v2)
    assert plan.restore == v1
    remove.apply_removal(state.graph_store(), plan)
    assert _status(v1) == ["registered"]


def test_cli_shows_the_plan_without_yes_and_removes_with_yes(client, data_dir, capsys):
    note_hash = _register(client, _account(client))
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


def test_cli_unknown_note_exits_with_1(client, capsys):
    state.reset()
    gc.collect()
    assert remove.main(["a" * 64]) == 1
    assert "bulunamadı" in capsys.readouterr().err
