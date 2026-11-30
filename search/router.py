# NOTEPROOF-FILE
# module:   search
# owner:    erdener         second: aysu
# story:    S5
# contract: 02#5.6 router, 02#7 GET /api/search
# depends:  search.service.search_notes, register.state.graph_store, register.errors
# status:   wip
"""GET /api/search: register/app.py bu router'ı bağlar. Kimlik gerekmez (02 bölüm 7)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from fastapi import APIRouter, Depends

from register.errors import INVALID_REQUEST, ApiError

from .service import UnknownConcept, search_notes

if TYPE_CHECKING:
    import pyoxigraph


def graph() -> "pyoxigraph.Store":
    """Kayıt servisinin paylaşılan deposu; testler app.dependency_overrides[graph] ile değiştirir."""
    from register.state import graph_store  # geç içe aktarma: register.app bu modülü yüklerken döngü olmasın

    return graph_store()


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
