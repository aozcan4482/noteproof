# NOTEPROOF-FILE
# module:   search
# owner:    erdener         second: aysu
# story:    S5, S6
# contract: 02#5.6 search_notes, NoteCard; 02#7 GET /api/search
# depends:  search.service, search.router, register.app
# status:   wip
"""Arama servisinin testleri. Notlar bellekteki bir Oxigraph deposuna, register/registration.py'nin
yazdığı üçlülerle (02 bölüm 4) yazılır; metinler sentetiktir."""

from __future__ import annotations

import pyoxigraph
import pytest
from fastapi.testclient import TestClient

from core.ns import NAMESPACE, account_iri, concept_iri, note_iri, proof_iri, registration_iri
from ontology.vocab import Vocabulary
from register.app import app
from search import router as search_router
from search.service import UnknownConcept, search_notes, topic_with_narrower

RDF_TYPE = "http://www.w3.org/1999/02/22-rdf-syntax-ns#type"
SCHEMA = "https://schema.org/"
PROV = "http://www.w3.org/ns/prov#"
XSD_DATETIME = pyoxigraph.NamedNode("http://www.w3.org/2001/XMLSchema#dateTime")
XSD_DECIMAL = pyoxigraph.NamedNode("http://www.w3.org/2001/XMLSchema#decimal")

FEES = "a" * 64
FEE_RATE = "b" * 64
KEYS = "c" * 64
OTHER = "d" * 64


def _n(iri: str) -> pyoxigraph.NamedNode:
    return pyoxigraph.NamedNode(iri)


def add_note(store, h, *, title, topics, author, registered_at, summary=None, proven=False):
    note, reg, account = _n(note_iri(h)), _n(registration_iri(h)), _n(account_iri(author))
    triples = [
        (note, _n(RDF_TYPE), _n(NAMESPACE + "Note")),
        (note, _n(NAMESPACE + "noteHash"), pyoxigraph.Literal(h)),
        (note, _n(SCHEMA + "name"), pyoxigraph.Literal(title)),
        (note, _n(NAMESPACE + "course"), _n(concept_iri("Course_SEN0401"))),
        (note, _n(PROV + "wasGeneratedBy"), reg),
        (note, _n(PROV + "wasAttributedTo"), account),
        (account, _n(SCHEMA + "alternateName"), pyoxigraph.Literal(author)),
        (reg, _n(PROV + "endedAtTime"), pyoxigraph.Literal(registered_at, datatype=XSD_DATETIME)),
    ]
    triples += [(note, _n(NAMESPACE + "topic"), _n(concept_iri(t))) for t in topics]
    if summary is not None:
        triples.append((note, _n(SCHEMA + "abstract"), pyoxigraph.Literal(summary)))
    if proven:
        triples.append((note, _n(NAMESPACE + "hasProof"), _n(proof_iri(h))))
    store.extend([pyoxigraph.Quad(*t) for t in triples])


def add_copy_warning(store, later, earlier, score):
    cw = _n(f"{NAMESPACE}copywarning/{later}-{earlier}")
    store.extend([pyoxigraph.Quad(*t) for t in [
        (cw, _n(RDF_TYPE), _n(NAMESPACE + "CopyWarning")),
        (cw, _n(NAMESPACE + "laterNote"), _n(note_iri(later))),
        (cw, _n(NAMESPACE + "earlierNote"), _n(note_iri(earlier))),
        (cw, _n(NAMESPACE + "score"), pyoxigraph.Literal(str(score), datatype=XSD_DECIMAL)),
    ]])


@pytest.fixture
def store(monkeypatch, tmp_path):
    monkeypatch.setenv("NOTEPROOF_DATA_DIR", str(tmp_path))
    s = pyoxigraph.Store()
    add_note(s, FEES, title="İşlem ücretleri ders notu", topics=["Topic_TransactionFees"], author="kuzgun",
             registered_at="2026-11-18T11:05:00Z", summary="Ücret, girdiler ile çıktılar arasındaki farktır.",
             proven=True)
    add_note(s, FEE_RATE, title="Ücret oranı özeti", topics=["Topic_FeeRate"], author="mavi_kalem",
             registered_at="2026-11-20T09:40:00Z")
    add_note(s, KEYS, title="Anahtarlar ve adresler", topics=["Topic_KeysAndAddresses", "Topic_DigitalSignatures"],
             author="kuzgun", registered_at="2026-11-22T15:00:00Z", summary="Özel anahtar, açık anahtar, adres.")
    return s


def test_s5_acceptance_topic_search_finds_notes_on_narrower_topics(store):
    cards = search_notes(store, course="Course_SEN0401", topic="Topic_Transactions")
    assert [c.note_hash for c in cards] == [FEE_RATE, FEES]  # en yeni önce
    assert [(c.author, c.registered_at) for c in cards] == [
        ("mavi_kalem", "2026-11-20T09:40:00Z"),
        ("kuzgun", "2026-11-18T11:05:00Z"),
    ]
    assert cards[0].topics == ["Topic_FeeRate"]
    assert cards[1].topics == ["Topic_TransactionFees"]


def test_topic_query_matches_vocabulary_narrower():
    vocabulary = Vocabulary.load()
    for course in vocabulary.courses():
        for topic in vocabulary.topics(course.id):
            assert topic_with_narrower(topic.id) == {topic.id, *vocabulary.narrower(topic.id)}, topic.id


def test_leaf_topic_finds_only_its_own_notes(store):
    assert [c.note_hash for c in search_notes(store, topic="Topic_FeeRate")] == [FEE_RATE]


def test_no_filter_lists_all_notes_newest_first(store):
    assert [c.note_hash for c in search_notes(store)] == [KEYS, FEE_RATE, FEES]


def test_note_with_two_topics_comes_once_with_both(store):
    (card,) = search_notes(store, topic="Topic_DigitalSignatures")
    assert card.note_hash == KEYS
    assert card.topics == ["Topic_DigitalSignatures", "Topic_KeysAndAddresses"]


@pytest.mark.parametrize("q", ["ücret", "ÜCRET", "Ucret oranı", "ucret orani", "işlem", "İŞLEM", "ISLEM"])
def test_text_search_ignores_case_and_turkish_i(store, q):
    hits = {c.note_hash for c in search_notes(store, q=q)}
    assert hits and hits <= {FEES, FEE_RATE}


def test_text_search_looks_in_summary_too(store):
    assert [c.note_hash for c in search_notes(store, q="açık anahtar")] == [KEYS]


def test_text_search_without_match_is_empty(store):
    assert search_notes(store, q="lightning") == []


def test_card_fields(store):
    fees = next(c for c in search_notes(store) if c.note_hash == FEES)
    assert fees.title == "İşlem ücretleri ders notu"
    assert fees.course == "Course_SEN0401"
    assert fees.summary.startswith("Ücret")
    rate = next(c for c in search_notes(store) if c.note_hash == FEE_RATE)
    assert rate.summary == ""


def test_proof_status_from_graph_or_proof_file(store, tmp_path):
    status = {c.note_hash: c.proof_status for c in search_notes(store)}
    assert status == {FEES: "proven", FEE_RATE: "pending", KEYS: "pending"}
    (tmp_path / "proofs").mkdir()
    (tmp_path / "proofs" / f"{KEYS}.json").write_text("{}", encoding="utf-8")
    assert {c.note_hash: c.proof_status for c in search_notes(store)}[KEYS] == "proven"


def test_s6_possible_copy_points_to_highest_scoring_earlier_note(store):
    add_note(store, OTHER, title="Ücretler", topics=["Topic_TransactionFees"], author="baykus",
             registered_at="2026-11-25T08:00:00Z")
    add_copy_warning(store, OTHER, FEE_RATE, 0.81)
    add_copy_warning(store, OTHER, FEES, 0.93)
    copy_of = {c.note_hash: c.possible_copy_of for c in search_notes(store)}
    assert copy_of[OTHER] == FEES
    assert copy_of[FEES] is None


@pytest.mark.parametrize("kwargs", [{"topic": "Topic_Yok"}, {"topic": "Course_SEN0401"}, {"course": "Course_YOK"},
                                    {"course": "Topic_FeeRate"}])
def test_unknown_course_or_topic_is_rejected(store, kwargs):
    with pytest.raises(UnknownConcept):
        search_notes(store, **kwargs)


def test_empty_store_returns_no_cards():
    assert search_notes(pyoxigraph.Store(), topic="Topic_Transactions") == []


# --- GET /api/search ----------------------------------------------------------------------------------

@pytest.fixture
def client(store):
    app.dependency_overrides[search_router.graph] = lambda: store
    yield TestClient(app)
    app.dependency_overrides.pop(search_router.graph, None)


def test_s5_api_search_returns_note_cards(client):
    response = client.get("/api/search", params={"course": "Course_SEN0401", "topic": "Topic_Transactions"})
    assert response.status_code == 200, response.text
    results = response.json()["results"]
    assert [r["noteHash"] for r in results] == [FEE_RATE, FEES]
    assert set(results[0]) == {"noteHash", "title", "course", "topics", "summary", "author", "registeredAt",
                               "proofStatus", "possibleCopyOf"}
    assert results[1]["proofStatus"] == "proven"


def test_api_empty_parameters_mean_no_filter(client):
    response = client.get("/api/search?course=&topic=&q=")
    assert response.status_code == 200
    assert len(response.json()["results"]) == 3


def test_api_unknown_topic_is_422_invalid_request(client):
    response = client.get("/api/search", params={"topic": "Topic_Yok"})
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "invalid_request"


# NP-TODO(arda): FastAPI 0.165'te include_router'la eklenen yollar _methods_for'a görünmüyor (405 yerine 404).
@pytest.mark.xfail(strict=False, reason="yeni FastAPI'de bilinen yol + yanlış metot 404 dönüyor (ARD)")
def test_api_search_wrong_method_is_405(client):
    response = client.post("/api/search")
    assert response.status_code == 405
    assert response.json()["error"]["code"] == "method_not_allowed"
