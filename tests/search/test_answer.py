# NOTEPROOF-FILE
# module:   search
# owner:    erdener         second: aysu
# story:    S5
# contract: 02#5.6 answer_from_cards; 02#7 GET /api/search/answer; 02#8 NOTEPROOF_SEARCH_ANSWERS
# depends:  search.answer, search.router, register.app, tests.tagger.fake_llm
# status:   wip
"""Arama yanıtının testleri (ERD-8). Dil modeli yerine FakeLLM; notlar test_search.py'deki gibi bellekteki depoda.

Kabul ölçütü: yanıtta grafikten gelmeyen bilgi yok; model kapalıyken arama yanıtsız ama çalışır.
"""

from __future__ import annotations

import json

import pyoxigraph
import pytest
from fastapi.testclient import TestClient

from ontology.vocab import Vocabulary
from register.app import app
from search import answer as answer_module
from search import router as search_router
from search.answer import ENV_SEARCH_ANSWERS, answer_from_cards, answers_enabled, build_prompt, parse_answer
from search.service import search_notes

from ..tagger.fake_llm import FakeLLM
from .test_search import FEE_RATE, FEES, KEYS, add_note

FEE_SUMMARY = ("Ücret, girdilerin toplamı ile çıktıların toplamı arasındaki farktır; "
               "madenciler yüksek ücretli işlemleri önce seçer.")
RATE_SUMMARY = "Ücret oranı, ücretin işlemin sanal boyutuna bölünmesiyle bulunur ve sat/vB ile yazılır."


@pytest.fixture
def vocabulary():
    return Vocabulary.load()


@pytest.fixture
def store(monkeypatch, tmp_path):
    monkeypatch.setenv("NOTEPROOF_DATA_DIR", str(tmp_path))
    s = pyoxigraph.Store()
    add_note(s, FEES, title="İşlem ücretleri", topics=["Topic_TransactionFees"], author="kuzgun",
             registered_at="2026-11-18T11:05:00Z", summary=FEE_SUMMARY)
    add_note(s, FEE_RATE, title="Ücret oranı", topics=["Topic_FeeRate"], author="mavi_kalem",
             registered_at="2026-11-20T09:40:00Z", summary=RATE_SUMMARY)
    add_note(s, KEYS, title="Anahtarlar ve adresler", topics=["Topic_KeysAndAddresses"], author="kuzgun",
             registered_at="2026-11-22T15:00:00Z", summary="Özel anahtar, açık anahtar ve adres.")
    return s


@pytest.fixture(autouse=True)
def fresh_cache(monkeypatch):
    monkeypatch.setattr(answer_module, "_cache", answer_module._Cache(answer_module.CACHE_SIZE))


def reply(*sentences):
    return json.dumps({"sentences": [{"text": t, "notes": n} for t, n in sentences]}, ensure_ascii=False)


def fee_cards(store):
    return search_notes(store, course="Course_SEN0401", topic="Topic_Transactions")  # [FEE_RATE, FEES]


def test_s5_answer_cites_only_notes_found_by_the_search(store, vocabulary):
    cards = fee_cards(store)
    llm = FakeLLM(reply(
        ("Ücret, girdilerin toplamı ile çıktıların toplamı arasındaki farktır.", [2]),
        ("Ücret oranı, ücretin işlemin sanal boyutuna bölünmesiyle bulunur.", [1]),
    ))
    sentences = answer_from_cards(cards, llm, vocabulary, topic="Topic_Transactions")
    assert [s.notes for s in sentences] == [[FEES], [FEE_RATE]]
    prompt, system = llm.calls[0]
    assert "Anahtarlar" not in prompt          # aramada olmayan not modele hiç gitmez
    assert FEE_SUMMARY in prompt and RATE_SUMMARY in prompt
    assert "Yalnızca sana verilen notlardaki bilgiyi" in system


def test_s5_answer_drops_sentences_without_a_valid_citation(store, vocabulary):
    cards = fee_cards(store)
    raw = reply(
        ("Ücret oranı sat/vB ile yazılır ve sanal boyuta bölünür.", [1]),       # geçerli
        ("Madenciler yüksek ücretli işlemleri önce seçer.", []),                 # atıfsız
        ("Ücret girdilerin toplamı ile çıktıların farkıdır.", [3]),              # aramada 3. not yok
        ("Ücret oranı girdilerin toplamıdır.", ["1"]),                           # numara değil
        ("Lightning ağı ödeme kanallarıyla anında ödeme sağlar.", [1]),          # notta olmayan bilgi
    )
    sentences = parse_answer(raw, cards, vocabulary)
    assert [s.text for s in sentences] == ["Ücret oranı sat/vB ile yazılır ve sanal boyuta bölünür."]


@pytest.mark.parametrize("raw", ["", "not json", '{"sentences": "yok"}', "[1, 2]", '{"sentences": [{"text": "x"}]}'])
def test_broken_model_output_gives_no_answer(store, vocabulary, raw):
    assert answer_from_cards(fee_cards(store), FakeLLM(raw), vocabulary) == []


def test_no_model_no_notes_or_no_summaries_gives_no_answer_without_calling_the_model(store, vocabulary, monkeypatch):
    llm = FakeLLM(reply(("Ücret oranı sanal boyuta bölünür.", [1])))
    assert answer_from_cards(fee_cards(store), None, vocabulary) == []
    assert answer_from_cards([], llm, vocabulary) == []
    empty = pyoxigraph.Store()
    add_note(empty, FEES, title="Özetsiz not", topics=["Topic_FeeRate"], author="kuzgun",
             registered_at="2026-11-18T11:05:00Z")
    assert answer_from_cards(search_notes(empty), llm, vocabulary) == []
    assert llm.calls == []


def test_model_error_does_not_break_the_answer(store, vocabulary):
    class Failing:
        def complete(self, prompt, *, system=None):
            raise RuntimeError("Dil modelinin istek sınırı aşıldı (HTTP 429)")

    assert answer_from_cards(fee_cards(store), Failing(), vocabulary) == []


def test_same_search_is_answered_from_the_cache(store, vocabulary):
    llm = FakeLLM(reply(("Ücret oranı sanal boyuta bölünür ve sat/vB ile yazılır.", [1])))
    first = answer_from_cards(fee_cards(store), llm, vocabulary, topic="Topic_Transactions")
    second = answer_from_cards(fee_cards(store), llm, vocabulary, topic="Topic_Transactions")
    assert first == second and len(llm.calls) == 1


def test_prompt_names_the_search_and_numbers_the_notes(store, vocabulary):
    prompt = build_prompt(fee_cards(store), vocabulary, course="Course_SEN0401", topic="Topic_Transactions", q="oran")
    assert '"oran"' in prompt and "konu: İşlemler" in prompt
    assert "[1] Başlık: Ücret oranı" in prompt and "[2] Başlık: İşlem ücretleri" in prompt


@pytest.mark.parametrize("value, enabled", [("", False), ("0", False), ("off", False), ("1", True), ("on", True),
                                            ("TRUE", True)])
def test_answers_are_off_unless_turned_on(monkeypatch, value, enabled):
    monkeypatch.setenv(ENV_SEARCH_ANSWERS, value)
    assert answers_enabled() is enabled


@pytest.fixture
def api(store):
    llm = FakeLLM(reply(("Ücret oranı, ücretin işlemin sanal boyutuna bölünmesiyle bulunur.", [1])))
    app.dependency_overrides[search_router.graph] = lambda: store
    app.dependency_overrides[search_router.llm] = lambda: llm
    yield TestClient(app), llm
    app.dependency_overrides.pop(search_router.graph, None)
    app.dependency_overrides.pop(search_router.llm, None)


def test_s5_api_answer_when_turned_on(api, monkeypatch):
    client, _ = api
    monkeypatch.setenv(ENV_SEARCH_ANSWERS, "1")
    r = client.get("/api/search/answer", params={"course": "Course_SEN0401", "topic": "Topic_Transactions"})
    assert r.status_code == 200
    assert r.json() == {"answer": {"sentences": [
        {"text": "Ücret oranı, ücretin işlemin sanal boyutuna bölünmesiyle bulunur.", "notes": [FEE_RATE]}]}}


def test_s5_api_answer_is_null_and_model_is_not_called_when_off(api, monkeypatch):
    client, llm = api
    monkeypatch.delenv(ENV_SEARCH_ANSWERS, raising=False)
    r = client.get("/api/search/answer", params={"topic": "Topic_Transactions"})
    assert r.status_code == 200 and r.json() == {"answer": None}
    assert llm.calls == []
    # Arama yanıttan bağımsız çalışır.
    assert len(client.get("/api/search", params={"topic": "Topic_Transactions"}).json()["results"]) == 2


def test_api_answer_unknown_topic_is_422(api, monkeypatch):
    client, _ = api
    monkeypatch.setenv(ENV_SEARCH_ANSWERS, "1")
    r = client.get("/api/search/answer", params={"topic": "Topic_Uydurma"})
    assert r.status_code == 422 and r.json()["error"]["code"] == "invalid_request"
