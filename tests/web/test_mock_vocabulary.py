# NOTEPROOF-FILE
# module:   tests/web
# owner:    erdener         second: burak
# story:    S3, S4
# contract: 02#7 GET /api/vocabulary
# depends:  ontology.vocab.Vocabulary, web/mock/vocabulary.json
# status:   wip
"""Arayüzün sahte sözlüğü (web/mock/vocabulary.json) gerçek sözlükle aynı olmalı.

Sözlük uç noktası (ARD-5) gelene kadar yükleme sayfası sözlüğü bu dosyadan okur, ama önizleme ve kayıt
gerçek API'ye gider. İki sözlük ayrışırsa tagger'ın önerdiği konu listede görünmez ya da listeden seçilen
konu shape'lere takılır (S4). ontology/courses.ttl değişince dosyayı yeniden üret:

    python -m tests.web.test_mock_vocabulary
"""

from __future__ import annotations

import json
import pathlib

from ontology.vocab import Vocabulary

MOCK = pathlib.Path(__file__).resolve().parents[2] / "web" / "mock" / "vocabulary.json"


def expected() -> dict:
    """02 bölüm 7'deki GET /api/vocabulary yanıtı, ontology/courses.ttl'den."""
    vocabulary = Vocabulary.load()
    return {
        "courses": [
            {
                "id": course.id,
                "labelTr": course.label_tr,
                "labelEn": course.label_en,
                "topics": [
                    {"id": t.id, "labelTr": t.label_tr, "labelEn": t.label_en, "broader": t.broader}
                    for t in vocabulary.topics(course.id)
                ],
            }
            for course in vocabulary.courses()
        ]
    }


def test_s4_mock_vocabulary_matches_ontology():
    assert json.loads(MOCK.read_text(encoding="utf-8")) == expected()


if __name__ == "__main__":
    MOCK.write_text(json.dumps(expected(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Yazıldı: {MOCK}")
