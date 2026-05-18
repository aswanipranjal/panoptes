"""RerankerPort — relevance re-ranking of recall results."""

from collections.abc import Sequence
from typing import Protocol, runtime_checkable

from panoptes.domain.recall import RecallResult


@runtime_checkable
class RerankerPort(Protocol):
    """Re-orders recall candidates by relevance to the query before they reach
    the LLM (default: a local BGE cross-encoder)."""

    def rerank(
        self,
        *,
        query: str,
        candidates: Sequence[RecallResult],
        top_k: int,
    ) -> list[RecallResult]:
        """Return the top_k candidates, re-ordered by relevance to the query."""
        ...
