"""BgeReranker — the RerankerPort implementation using a local BGE
cross-encoder."""

from collections.abc import Sequence

from panoptes.domain.recall import RecallResult


class BgeReranker:
    """Implements RerankerPort with a local BGE cross-encoder model."""

    def __init__(self, *, model: str) -> None:
        self._model = model

    def rerank(
        self,
        *,
        query: str,
        candidates: Sequence[RecallResult],
        top_k: int,
    ) -> list[RecallResult]:
        raise NotImplementedError
