# NOTEPROOF-FILE
# module:   register
# owner:    arda            second: burak
# story:    -
# contract: -
# depends:  core.graph.open_store, core.config.data_dir, ontology.vocab.Vocabulary.load, tagger.llm.client_from_env
# status:   wip
"""Kayıt servisinin paylaşılan kaynakları: grafik deposu, hesap tablosu, sözlük, dil modeli, kopya havuzu,
önizlemeler.

Oxigraph aynı klasörü aynı anda iki kez açamaz (kilit koyar); bu yüzden depo süreç başına bir kez açılır
ve bütün uç noktalar onu paylaşır. Uç noktalar bu fonksiyonları FastAPI'nin Depends'i ile alır; testler
NOTEPROOF_DATA_DIR'i geçici bir klasöre çevirip reset() çağırır ya da app.dependency_overrides kullanır.
"""

from __future__ import annotations

import logging
from functools import lru_cache
from typing import TYPE_CHECKING, Callable

from anchor.store import Store as AnchorStore
from copywarn import CopyChecker
from core.config import data_dir
from core.graph import open_store
from ontology.vocab import Vocabulary
from tagger.llm import LLMClient, client_from_env

from .accounts import ACCOUNTS_DB, AccountStore
from .pool import load_copy_pool
from .preview import PreviewCache

if TYPE_CHECKING:
    import pyoxigraph

log = logging.getLogger(__name__)


@lru_cache(maxsize=1)
def graph_store() -> "pyoxigraph.Store":
    return open_store()


@lru_cache(maxsize=1)
def account_store() -> AccountStore:
    return AccountStore(data_dir() / ACCOUNTS_DB)


def anchor_queue() -> Callable[[], AnchorStore]:
    """Zaman damgası kuyruğunu (Burak, 02#5.5) açan fabrika: data/noteproof.sqlite (02 bölüm 2).

    Store paylaşılmaz, her kayıtta yeniden açılır: SQLite bağlantısını açıldığı iş parçacığına bağlar,
    FastAPI ise istekleri farklı iş parçacıklarında çalıştırır.
    """
    path = str(data_dir() / "noteproof.sqlite")
    return lambda: AnchorStore(path)


@lru_cache(maxsize=1)
def vocabulary() -> Vocabulary:
    return Vocabulary.load()


@lru_cache(maxsize=1)
def llm_client() -> LLMClient | None:
    """K-005 dil modeli istemcisi; NOTEPROOF_LLM_* tanımlı değilse None (önizleme öneri vermeden çalışır)."""
    try:
        return client_from_env()
    except RuntimeError as exc:
        log.warning("Dil modeli yapılandırılmamış; etiket önerisi verilmeyecek: %s", exc)
        return None


@lru_cache(maxsize=1)
def copy_checker() -> CopyChecker:
    """Kopya havuzu: ilk kullanımda grafikteki bütün notlarla kurulur (ARD-6); sonra kayıtlar CopyChecker.add ile."""
    return load_copy_pool(graph_store(), data_dir())


@lru_cache(maxsize=1)
def preview_cache() -> PreviewCache:
    return PreviewCache()


def reset() -> None:
    """Önbelleğe alınmış kaynakları bırakır (testler ve veri klasörü değişince)."""
    for cached in (graph_store, account_store, vocabulary, llm_client, copy_checker, preview_cache):
        cached.cache_clear()
