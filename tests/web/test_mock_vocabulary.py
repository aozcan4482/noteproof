# NOTEPROOF-FILE
# module:   tests/web
# owner:    erdener         second: burak
# story:    S3, S4
# contract: 02#7 GET /api/vocabulary
# depends:  ontology.vocab.Vocabulary, web/mock/vocabulary.json, register.app GET /api/vocabulary
# status:   wip
"""Arayüzün sahte sözlüğü (web/mock/vocabulary.json) ve GET /api/vocabulary yanıtı aynı olmalı.

Sahte veri sayfalar sunucusuz denenirken (USE_MOCK) kullanılır; gerçek sözlükten ayrışırsa sunucusuz
denemede sözlükte olmayan konular görünür. Ayrıca kayıt servisinin yanıtının 02 bölüm 7'deki biçimde
kaldığını denetler.
ontology/courses.ttl değişince dosyayı yeniden üret:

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


def test_s4_api_vocabulary_matches_the_mock_shape():
    from fastapi.testclient import TestClient

    from register.app import app

    response = TestClient(app).get("/api/vocabulary")
    assert response.status_code == 200
    assert response.json() == expected()


if __name__ == "__main__":
    MOCK.write_text(json.dumps(expected(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Yazıldı: {MOCK}")
