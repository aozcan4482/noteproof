# NOTEPROOF-FILE
# module:   search
# owner:    erdener         second: aysu
# story:    S5
# contract: 02#5.6 router, 02#7 GET /api/search, GET /api/search/answer
# depends:  search.service.search_notes, search.answer, register.state.graph_store, register.state.llm_client,
#           register.state.vocabulary, register.errors
# status:   wip
"""GET /api/search ve GET /api/search/answer: register/app.py bu router'ı bağlar. Kimlik gerekmez (02 bölüm 7)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from fastapi import APIRouter, Depends

from register.errors import INVALID_REQUEST, ApiError

from .answer import answer_from_cards, answers_enabled
from .service import UnknownConcept, search_notes

if TYPE_CHECKING:
    import pyoxigraph


def graph() -> "pyoxigraph.Store":
    """Kayıt servisinin paylaşılan deposu; testler app.dependency_overrides[graph] ile değiştirir."""
    from register.state import graph_store  # geç içe aktarma: register.app bu modülü yüklerken döngü olmasın

    return graph_store()


def llm():
    """Etiket önerisiyle aynı dil modeli istemcisi (K-005); yapılandırılmamışsa None."""
    from register.state import llm_client

    return llm_client()


def vocabulary():
    from register.state import vocabulary as shared_vocabulary

    return shared_vocabulary()


# NP-CONTRACT(02#5.6): GET /api/search; register/app.py bunu bağlar.
router = APIRouter()


@router.get("/api/search")
def search(course: str = "", topic: str = "", q: str = "", store=Depends(graph)) -> dict:
    """Boş parametre süzgeç yok demektir; sonuç {"results": [not kartı, ...]}."""
    try:
        cards = search_notes(store, course=course or None, topic=topic or None, q=q or None)
    except UnknownConcept as exc:
        raise ApiError(422, INVALID_REQUEST, str(exc)) from exc
    return {"results": [card.to_json() for card in cards]}


# NP-CONTRACT(02#7): GET /api/search/answer → {"answer": null} ya da {"answer": {"sentences": [{"text", "notes"}]}}.
@router.get("/api/search/answer")
def search_answer(course: str = "", topic: str = "", q: str = "", store=Depends(graph), client=Depends(llm),
                  vocab=Depends(vocabulary)) -> dict:
    """Aramayla aynı süzgeçler; yanıt yalnızca bulunan notlardan, her cümle atıflı (ERD-8).

    Özellik kapalıysa (NOTEPROOF_SEARCH_ANSWERS), model yoksa, not yoksa ya da model hata verirse
    {"answer": null}: arama sayfası yanıt kutusunu göstermez, arama bundan etkilenmez.
    """
    if not answers_enabled():
        return {"answer": None}
    try:
        cards = search_notes(store, course=course or None, topic=topic or None, q=q or None)
    except UnknownConcept as exc:
        raise ApiError(422, INVALID_REQUEST, str(exc)) from exc
    sentences = answer_from_cards(cards, client, vocab, course=course or None, topic=topic or None, q=q or None)
    return {"answer": {"sentences": [s.to_json() for s in sentences]} if sentences else None}
