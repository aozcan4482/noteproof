# NOTEPROOF-FILE
# module:   evalset
# owner:    emine           second: aleyna
# story:    S6
# contract: -
# depends:  copywarn.CopyChecker.score, copywarn.text
# status:   stable
"""Benzerlik yöntemlerini aynı notlar ve aynı planted copy'lerle karşılaştırır (EMN-R1).

Yöntemler:
  current     -> copywarn'ın kendisi: karakter 5-gram kosinüs ile kelime 3-shingle containment'ın büyüğü (K-002)
  char-cosine -> yalnızca karakter 5-gram kosinüs
  containment -> yalnızca kelime 3-shingle containment (iki yön, büyüğü)
  tfidf-word  -> kelime TF-IDF kosinüs; IDF özgün notlardan hesaplanır (ek bağımlılık yok)

Her yöntem için iki sayı ölçülür:
  copy_min    -> planted copy'lerin kendi kaynaklarına en düşük skoru
  orig_max    -> farklı yazarların özgün notları arasındaki en yüksek skor
Ayrım payı = copy_min - orig_max. Pay pozitifse aradaki her eşik bütün kopyaları yakalar ve hiç yanlış
alarm vermez. Ayrıca 0,60 eşiğinde yakalanan kopya ve yanlış alarm sayısı raporlanır.

Rapora not metni yazılmaz; yalnızca kimlikler ve sayılar.

Çalıştırma (repo kökünden):
    python -m evalset.compare_methods              # evalset/ notları ve plant() kopyaları
    python -m evalset.compare_methods --synthetic  # tests/copywarn/fixtures.py'deki sentetik notlar
"""

from __future__ import annotations

import argparse
import itertools
import math
from collections import Counter
from dataclasses import dataclass
from typing import Callable

from copywarn import CopyChecker
from copywarn import text as T

from .data import EvalNote, PlantedCopy, load_notes
from .plant import plant

THRESHOLD = 0.60

Scorer = Callable[[str, str], float]


@dataclass(frozen=True)
class Result:
    method: str
    copy_min: float
    orig_max: float
    caught: int  # THRESHOLD'da kaynağına bağlanan kopya
    copies: int
    false_alarms: int  # THRESHOLD'u geçen farklı yazar özgün not çifti
    pairs: int
    weakest_copy: str  # copy_min'i veren kopyanın dönüşümü

    @property
    def margin(self) -> float:
        return round(self.copy_min - self.orig_max, 4)


def _char_cosine(a: str, b: str) -> float:
    return T.cosine(T.tf_vector(T.char_ngrams(a)), T.tf_vector(T.char_ngrams(b)))


def _containment(a: str, b: str) -> float:
    sa, sb = T.shingles(a), T.shingles(b)
    return max(T.containment(sa, sb), T.containment(sb, sa))


def tfidf_scorer(corpus: list[str]) -> Scorer:
    """Kelime TF-IDF kosinüs. IDF yalnızca `corpus`tan (özgün notlar) hesaplanır; bilinmeyen kelimenin IDF'i en yüksek değerdir."""
    docs = [set(T.words(t)) for t in corpus]
    n = len(docs)
    df = Counter(w for d in docs for w in d)
    unseen = math.log((1 + n) / 1) + 1

    def vec(text: str) -> dict[str, float]:
        tf = Counter(T.words(text))
        v = {w: (1 + math.log(c)) * (math.log((1 + n) / (1 + df[w])) + 1 if w in df else unseen) for w, c in tf.items()}
        norm = math.sqrt(sum(x * x for x in v.values()))
        return {w: x / norm for w, x in v.items()} if norm else {}

    return lambda a, b: T.cosine(vec(a), vec(b))


def scorers(notes: list[EvalNote]) -> dict[str, Scorer]:
    checker = CopyChecker()
    return {
        "current": lambda a, b: checker.score(a, b)[0],
        "char-cosine": _char_cosine,
        "containment": _containment,
        "tfidf-word": tfidf_scorer([n.text for n in notes]),
    }


def compare(notes: list[EvalNote], copies: list[PlantedCopy], threshold: float = THRESHOLD) -> list[Result]:
    by_id = {n.id: n for n in notes}
    pairs = [(a, b) for a, b in itertools.combinations(notes, 2) if a.author != b.author]
    out = []
    for name, score in scorers(notes).items():
        cs = [(score(c.text, by_id[c.source_id].text), c.transform) for c in copies]
        os_ = [score(a.text, b.text) for a, b in pairs]
        weakest = min(cs)
        out.append(
            Result(
                name,
                round(weakest[0], 4),
                round(max(os_, default=0.0), 4),
                sum(s >= threshold for s, _ in cs),
                len(cs),
                sum(s >= threshold for s in os_),
                len(pairs),
                weakest[1],
            )
        )
    return out


def synthetic_notes() -> list[EvalNote]:
    """tests/copywarn/fixtures.py'deki sentetik notlar; her not farklı bir yazarın (test_evalset ile aynı düzen)."""
    from tests.copywarn.fixtures import NOTES

    return [
        EvalNote(nid, "SEN0401", ("Topic_X",), f"yazar-{i:02d}", f"2026-11-{1 + i:02d}T10:00:00", text)
        for i, (nid, text) in enumerate(NOTES.items())
    ]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Benzerlik yöntemlerini karşılaştır (EMN-R1)")
    ap.add_argument("--synthetic", action="store_true", help="tests/copywarn/fixtures.py notlarıyla")
    a = ap.parse_args(argv)
    notes = synthetic_notes() if a.synthetic else load_notes()
    if not notes:
        print("Not yok: evalset/manifest.csv boş.")
        return 1
    copies = plant(notes)
    pairs = sum(1 for x, y in itertools.combinations(notes, 2) if x.author != y.author)
    print(f"{len(notes)} not, {len(copies)} planted copy, {pairs} farklı yazar özgün çift, eşik {THRESHOLD}")
    print(f"{'yöntem':<12} {'copy_min':>8} {'orig_max':>8} {'pay':>7}  yakalanan  yanlış alarm  en zor kopya")
    for r in compare(notes, copies):
        print(f"{r.method:<12} {r.copy_min:>8.3f} {r.orig_max:>8.3f} {r.margin:>7.3f}  "
              f"{r.caught:>4}/{r.copies:<4}  {r.false_alarms:>4}/{r.pairs:<6}  {r.weakest_copy}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
