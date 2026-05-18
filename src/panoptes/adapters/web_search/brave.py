"""BraveWebSearch — the WebSearchPort implementation using the Brave Search
API."""

from panoptes.domain.recall import WebResult


class BraveWebSearch:
    """Implements WebSearchPort using the Brave Search API — the only external
    egress in Panoptes (ADR 0002).

    Receives a reformulated query, never raw Snapshot content (ADR 0001).
    """

    def __init__(self, *, api_key: str) -> None:
        self._api_key = api_key

    def search(self, query: str, *, count: int = 5) -> list[WebResult]:
        raise NotImplementedError
