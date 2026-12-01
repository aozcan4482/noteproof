# NOTEPROOF-FILE
# module:   ontology
# owner:    eylem           second: aleyna
# story:    S1, S4, S5, S6
# contract: 02#4 Veri modeli, 02#5.6 search_notes
# depends:  register.registration.build_note_graph, register.accounts, search.service.search_notes,
#           shapes.validate.validate_note
# status:   stable
"""Entegrasyon testleri (EYL-7): kayıt servisi ve arama, ontolojinin terimleriyle birlikte çalışıyor mu.

Üç soruyu yanıtlar:
1. Kayıt servisinin gerçekten ürettiği not grafiği (`build_note_graph`, Arda) yalnızca
   `ontology/noteproof.ttl`'de tanımlı np: terimlerini kullanıyor mu ve shape'lerden geçiyor mu?
2. Aramanın SPARQL sorguları (`search/queries/*.rq`, Erdener) yalnızca tanımlı np: terimlerini kullanıyor mu?
3. Kayıt servisinin ürettiği not, aramada üst konusuyla (skos:narrower*) bulunuyor mu?

Arama testleri kayıt servisinin üçlülerini elle kuruyor; bu dosya ikisini gerçek kodla uç uca bağlar.
Bir terim bir tarafta değişip diğerinde değişmezse burada kırmızı olur.
"""

from __future__ import annotations

import re
from pathlib import Path

import pyoxigraph
import pytest
import rdflib
from rdflib.namespace import OWL, RDF

from copywarn.checker import CopyWarning
from core.ns import NAMESPACE, account_iri
from register import accounts
from register.preview import PreviewEntry
from register.registration import Confirmation, build_note_graph
from search.service import search_notes
from shapes.validate import validate_note

ROOT = Path(__file__).resolve().parents[2]
ONTOLOGY_TTL = ROOT / "ontology" / "noteproof.ttl"
SEARCH_QUERIES = ROOT / "search" / "queries"

NOTE_HASH = "ab" * 32
EARLIER_HASH = "cd" * 32
PSEUDONYM = "mavi_kalem"
REGISTERED_AT = "2026-11-29T12:00:00Z"

# courses.ttl'deki şema; Course_ ve Topic_ kavramları sözlükten gelir, ontolojide terim değildir.
VOCABULARY_TERMS = {"CourseScheme"}
_CONCEPT = re.compile(r"^(Course|Topic)_")


@pytest.fixture(scope="module")
def defined_terms() -> set[str]:
    g = rdflib.Graph()
    g.parse(str(ONTOLOGY_TTL), format="turtle")
    out = set()
    for kind in (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty):
        for subject in g.subjects(RDF.type, kind):
            if str(subject).startswith(NAMESPACE):
                out.add(str(subject)[len(NAMESPACE):])
    return out


def _registered_note_graph() -> rdflib.Graph:
    """Kayıt servisinin onaylanmış bir not için ürettiği grafik; olası kopya uyarısı da var."""
    entry = PreviewEntry(
        token="test-token",
        account=account_iri(PSEUDONYM),
        note_hash=NOTE_HASH,
        data=b"Fee rate notu",
        media_type="text/plain",
        filename="fee-rate.txt",
        text="Fee rate is measured in sat/vB.",
        suggestion=None,
        copy_warnings=[
            CopyWarning(
                earlier_note_id=EARLIER_HASH,
                earlier_author="kuzgun",
                earlier_registered_at="2026-11-20T10:00:00Z",
                earlier_proof="",
                score=0.93,
                method="char-cosine",
            )
        ],
        already_registered=None,
    )
    confirmation = Confirmation(
        title="Ücret oranı notu",
        course="Course_SEN0401",
        topics=["Topic_FeeRate"],
        summary="Ücret oranı sat/vB ile ölçülür.",
    )
    return build_note_graph(entry, confirmation, REGISTERED_AT)


def _np_terms_used(graph: rdflib.Graph) -> set[str]:
    """Grafikte yüklem ya da rdf:type olarak geçen np: terimleri (örnek ve kavram IRI'leri hariç)."""
    used = set()
    for subject, predicate, obj in graph:
        if str(predicate).startswith(NAMESPACE):
            used.add(str(predicate)[len(NAMESPACE):])
        if predicate == RDF.type and str(obj).startswith(NAMESPACE):
            used.add(str(obj)[len(NAMESPACE):])
    return used


# -- 1. kayıt servisi ---------------------------------------------------------------------------------

def test_registered_note_graph_uses_only_ontology_terms(defined_terms: set[str]) -> None:
    used = _np_terms_used(_registered_note_graph())
    assert used, "kayıt grafiğinde hiç np: terimi yok"
    assert used <= defined_terms, f"ontolojide olmayan terimler: {sorted(used - defined_terms)}"


def test_registered_note_with_copy_warning_conforms_to_the_shapes() -> None:
    report = validate_note(_registered_note_graph())
    assert report.conforms, report.violations


def test_account_class_is_the_ontology_class(defined_terms: set[str]) -> None:
    assert accounts.NP_STUDENT_ACCOUNT == NAMESPACE + "StudentAccount"
    assert "StudentAccount" in defined_terms


# -- 2. arama sorguları -------------------------------------------------------------------------------

def test_search_queries_use_only_ontology_terms(defined_terms: set[str]) -> None:
    files = sorted(SEARCH_QUERIES.glob("*.rq"))
    assert files, "search/queries/ altında sorgu yok"
    for path in files:
        lines = [line for line in path.read_text(encoding="utf-8").splitlines() if not line.lstrip().startswith("#")]
        terms = set(re.findall(r"\bnp:([A-Za-z_][A-Za-z0-9_]*)", "\n".join(lines)))
        unknown = {t for t in terms if t not in defined_terms and t not in VOCABULARY_TERMS and not _CONCEPT.match(t)}
        assert not unknown, f"{path.name}: ontolojide olmayan terimler: {sorted(unknown)}"


# -- 3. uç uca: kayıt → arama -------------------------------------------------------------------------

def test_registered_note_is_found_by_its_broader_topic(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    # S5: Topic_FeeRate etiketli not, Topic_Transactions (iki düzey yukarısı) aranınca bulunur.
    monkeypatch.setenv("NOTEPROOF_DATA_DIR", str(tmp_path))
    store = pyoxigraph.Store()
    nt = _registered_note_graph().serialize(format="nt", encoding="utf-8")
    store.extend(list(pyoxigraph.parse(nt, pyoxigraph.RdfFormat.N_TRIPLES)))
    # Hesabın takma adını kayıt servisi hesap açılırken yazar (register/accounts.py).
    store.add(pyoxigraph.Quad(
        pyoxigraph.NamedNode(account_iri(PSEUDONYM)),
        pyoxigraph.NamedNode("https://schema.org/alternateName"),
        pyoxigraph.Literal(PSEUDONYM),
    ))

    cards = search_notes(store, course="Course_SEN0401", topic="Topic_Transactions")

    assert [c.note_hash for c in cards] == [NOTE_HASH]
    card = cards[0]
    assert card.topics == ["Topic_FeeRate"]
    assert card.author == PSEUDONYM
    assert card.title == "Ücret oranı notu"
    assert card.possible_copy_of == EARLIER_HASH


def test_registered_note_is_not_found_under_an_unrelated_topic(monkeypatch: pytest.MonkeyPatch,
                                                                 tmp_path: Path) -> None:
    monkeypatch.setenv("NOTEPROOF_DATA_DIR", str(tmp_path))
    store = pyoxigraph.Store()
    nt = _registered_note_graph().serialize(format="nt", encoding="utf-8")
    store.extend(list(pyoxigraph.parse(nt, pyoxigraph.RdfFormat.N_TRIPLES)))
    assert search_notes(store, topic="Topic_KeysAndAddresses") == []
