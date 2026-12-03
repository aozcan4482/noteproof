# NOTEPROOF-FILE
# module:   tests/e2e
# owner:    emine           second: aleyna
# story:    S1-S7
# contract: -
# depends:  tests/register/conftest.py (data_dir, client), tests/anchor/fake_rpc.FakeRPC
# status:   stable
"""Uçtan uca testlerin ortak parçaları.

Kayıt servisinin geçici veri klasörü ve istemcisi Arda'nın fikstürlerinden gelir; burada yalnızca dil
modeli (FakeLLM, ağa çıkmaz) ve sahte Bitcoin node'u (FakeRPC, bitcoind gerekmez) eklenir.
"""

from __future__ import annotations

import io
import json

import pytest

from register import state
from register.app import app
from tests.anchor.fake_rpc import FakeRPC
from tests.register.conftest import client, data_dir  # noqa: F401  (pytest fikstürleri)
from tests.register.test_preview import FakeLLM

SUGGESTION = {
    "course": "Course_SEN0401",
    "topics": ["Topic_TransactionFees", "Topic_Uydurma"],  # ikincisi sözlükte yok: süzülmeli
    "summary": "Not işlem ücretlerini anlatır. Ücret oranının bloğa girişi etkilediğini açıklar.",
}


@pytest.fixture(autouse=True)
def llm():
    fake = FakeLLM(json.dumps(SUGGESTION))
    app.dependency_overrides[state.llm_client] = lambda: fake
    yield fake
    app.dependency_overrides.pop(state.llm_client, None)


@pytest.fixture
def rpc():
    return FakeRPC(chain="signet")


class Student:
    """Arayüzün yaptığı çağrıları yapan, takma adlı bir öğrenci."""

    def __init__(self, client, pseudonym: str) -> None:
        self.client = client
        self.pseudonym = pseudonym
        response = client.post("/api/accounts", json={"pseudonym": pseudonym})
        assert response.status_code == 201, response.text
        self.token = response.json()["token"]

    def preview(self, data: bytes, name: str = "not.txt", content_type: str = "text/plain"):
        files = {"file": (name, io.BytesIO(data), content_type)}
        return self.client.post("/api/notes/preview", files=files, headers={"X-NoteProof-Token": self.token})

    def confirm(self, preview_token: str, **overrides):
        body = {
            "previewToken": preview_token,
            "title": "İşlem ücretleri",
            "course": "Course_SEN0401",
            "topics": ["Topic_TransactionFees"],
            "summary": SUGGESTION["summary"],
            "confirmed": True,
        }
        body.update(overrides)
        return self.client.post("/api/notes", json=body, headers={"X-NoteProof-Token": self.token})

    def upload(self, data: bytes, **overrides) -> str:
        """Yükle → önizle → (etiketleri değiştirmeden) onayla. Notun hash'ini döndürür."""
        preview = self.preview(data)
        assert preview.status_code == 200, preview.text
        response = self.confirm(preview.json()["previewToken"], **overrides)
        assert response.status_code == 201, response.text
        return response.json()["noteHash"]
