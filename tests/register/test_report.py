# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    S3, S4
# contract: 01#6 O2, O6 (etiket kısmı)
# depends:  register.report
# status:   wip
"""O2 ve O6 (etiket kısmı) ölçümünün testleri (ARD-9)."""

from __future__ import annotations

import json

import pyoxigraph
import pytest

from core.ns import NAMESPACE, note_iri, registration_iri
from register import report, state

from .test_register import _account, _confirm, _preview, llm  # noqa: F401  (llm: autouse fixture)
from .test_preview import NOTE

OTHER = "Anahtarlar ve adresler: bir adres açık anahtarın özetidir.".encode()
XSD = "http://www.w3.org/2001/XMLSchema#"


def _register(client, data=NOTE) -> str:
    token = _account(client, f"yazar{len(data)}")
    response = _confirm(client, token, _preview(client, token, data)["previewToken"])
    assert response.status_code == 201, response.text
    return response.json()["noteHash"]


def _insert_unconfirmed_note(graph, note_hash: str, ended: str) -> None:
    """Kayıt servisinin asla yazmayacağı bir not: onaysız ve sözlükte olmayan konulu (ölçüm bunu yakalamalı)."""
    n, reg = pyoxigraph.NamedNode(note_iri(note_hash)), pyoxigraph.NamedNode(registration_iri(note_hash))
    np = lambda local: pyoxigraph.NamedNode(f"{NAMESPACE}{local}")  # noqa: E731
    graph.extend([
        pyoxigraph.Quad(n, pyoxigraph.NamedNode("http://www.w3.org/1999/02/22-rdf-syntax-ns#type"), np("Note")),
        pyoxigraph.Quad(n, np("noteHash"), pyoxigraph.Literal(note_hash)),
        pyoxigraph.Quad(n, np("course"), np("Course_SEN0401")),
        pyoxigraph.Quad(n, np("topic"), np("Topic_Uydurma")),
        pyoxigraph.Quad(n, np("tagsConfirmed"),
                        pyoxigraph.Literal("false", datatype=pyoxigraph.NamedNode(XSD + "boolean"))),
        pyoxigraph.Quad(n, pyoxigraph.NamedNode("http://www.w3.org/ns/prov#wasGeneratedBy"), reg),
        pyoxigraph.Quad(reg, pyoxigraph.NamedNode("http://www.w3.org/ns/prov#endedAtTime"),
                        pyoxigraph.Literal(ended, datatype=pyoxigraph.NamedNode(XSD + "dateTime"))),
    ])


def test_registered_notes_give_o2_100_and_o6_labels_0(client):
    _register(client)
    _register(client, OTHER)
    r = report.build_report(state.graph_store())
    assert r["notes"] == 2
    assert (r["O2"]["conforming"], r["O2"]["total"], r["O2"]["percent"]) == (2, 2, 100.0)
    assert r["O6_labels"]["unconfirmedTags"] == 0
    assert r["nonConforming"] == []


def test_a_note_that_breaks_the_rules_is_counted_and_listed(client):
    _register(client)
    _insert_unconfirmed_note(state.graph_store(), "b" * 64, "2026-12-06T10:00:00Z")
    r = report.build_report(state.graph_store())
    assert (r["O2"]["conforming"], r["O2"]["total"], r["O2"]["percent"]) == (1, 2, 50.0)
    assert r["O6_labels"]["unconfirmedTags"] == 2  # ders + konu
    (failure,) = r["nonConforming"]
    assert failure["noteHash"] == "b" * 64
    assert {v["path"] for v in failure["violations"]} >= {"np:tagsConfirmed", "np:topic"}


def test_window_filters_by_registration_time(client):
    _register(client)  # bugün kaydedildi
    _insert_unconfirmed_note(state.graph_store(), "c" * 64, "2026-11-01T10:00:00Z")
    r = report.build_report(state.graph_store(), since=report.parse_time("2026-12-01"))
    assert r["notes"] == 1 and r["O2"]["percent"] == 100.0 and r["O6_labels"]["unconfirmedTags"] == 0
    old = report.build_report(state.graph_store(), until=report.parse_time("2026-12-01"))
    assert old["notes"] == 1 and old["O6_labels"]["unconfirmedTags"] == 2


def test_empty_graph_has_no_percent(client):
    r = report.build_report(state.graph_store())
    assert r["notes"] == 0 and r["O2"]["percent"] is None


def test_cli_reads_while_the_server_holds_the_store(client, capsys, tmp_path):
    _register(client)
    state.graph_store().flush()  # sunucu açık: kilit state'te; komut salt-okunur açar
    out = tmp_path / "o2.json"
    assert report.main(["--out", str(out)]) == 0
    printed = json.loads(capsys.readouterr().out)
    assert printed["O2"]["percent"] == 100.0
    assert json.loads(out.read_text(encoding="utf-8")) == printed


def test_cli_without_a_graph_exits_with_2(monkeypatch, tmp_path, capsys):
    monkeypatch.setenv("NOTEPROOF_DATA_DIR", str(tmp_path / "bos"))
    assert report.main([]) == 2
    assert "açılamadı" in capsys.readouterr().err


@pytest.mark.parametrize("text", ["2026-12-05", "2026-12-05T10:00:00Z", "2026-12-05T13:00:00+03:00"])
def test_parse_time_accepts_dates_and_times(text):
    assert report.parse_time(text).tzinfo is not None
