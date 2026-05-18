"""The recall service — hybrid retrieval over the user's history."""

from datetime import datetime

from panoptes.domain.ports.embedding import EmbeddingPort
from panoptes.domain.ports.reranker import RerankerPort
from panoptes.domain.ports.storage import StoragePort
from panoptes.domain.recall import RecallResult

DEFAULT_RECALL_LIMIT = 50
DEFAULT_RERANK_TOP_K = 10


class RecallService:
    """Runs a recall query: embed the query, hybrid-search the store (vector +
    FTS5 + RRF fusion), then re-rank the candidates locally."""

    def __init__(
        self,
        *,
        storage: StoragePort,
        embedding: EmbeddingPort,
        reranker: RerankerPort,
    ) -> None:
        self._storage = storage
        self._embedding = embedding
        self._reranker = reranker

    def recall(
        self,
        *,
        query: str,
        after: datetime | None = None,
        before: datetime | None = None,
        app_name: str | None = None,
        top_k: int = DEFAULT_RERANK_TOP_K,
    ) -> list[RecallResult]:
        """Recall the most relevant results for a query, re-ranked."""
        raise NotImplementedError
