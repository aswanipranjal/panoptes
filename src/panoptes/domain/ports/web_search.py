"""WebSearchPort — the web-search escalation."""

from typing import Protocol, runtime_checkable

from panoptes.domain.recall import WebResult


@runtime_checkable
class WebSearchPort(Protocol):
    """The web-search escalation (default: Brave Search).

    The ONLY external egress in Panoptes (ADR 0002). It receives a reformulated
    query string — never raw Snapshot content (ADR 0001) — and the egress is
    disclosed to the user after the fact (ADR 0006).
    """

    def search(self, query: str, *, count: int = 5) -> list[WebResult]:
        """Run a web search for a reformulated query."""
        ...
