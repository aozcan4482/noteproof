# NOTEPROOF-FILE
# module:   evalset
# owner:    emine           second: aleyna
# story:    S6
# contract: -
# depends:  -
# status:   stable
"""EMN-R1 karşılaştırma betiğinin testi, sentetik notlarla."""

from evalset import compare_methods as cm
from evalset.plant import plant


def test_tfidf_identical_text_scores_one_and_disjoint_zero():
    score = cm.tfidf_scorer(["blok zincir madenci", "anahtar imza adres"])
    assert abs(score("blok zincir madenci", "blok zincir madenci") - 1.0) < 1e-9
    assert score("blok zincir", "anahtar imza") == 0.0


def test_compare_reports_every_method_on_synthetic_notes():
    notes = cm.synthetic_notes()
    results = {r.method: r for r in cm.compare(notes, plant(notes))}
    assert set(results) == {"current", "char-cosine", "containment", "tfidf-word"}
    current = results["current"]
    # K-002: mevcut yöntem bütün kopyaları yakalar, özgün notlarda yanlış alarm vermez.
    assert current.caught == current.copies == 20
    assert current.false_alarms == 0
    assert current.margin > 0
