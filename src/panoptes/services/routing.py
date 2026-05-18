"""The routing service — ADR 0006's bounded post-recall decision DAG."""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field

from panoptes.domain.conversation import Message
from panoptes.domain.ports.inference import InferencePort
from panoptes.domain.ports.storage import StoragePort
from panoptes.domain.ports.web_search import WebSearchPort
from panoptes.domain.recall import RecallResult


class RoutingAction(str, Enum):
    """The three choices the LLM may make after seeing recall context."""

    ANSWER = "answer"
    ANALYTICS = "analytics"
    WEB = "web"


class RoutingDecision(BaseModel):
    """The structured decision the LLM emits post-recall (ADR 0006). Passed as
    the schema to InferencePort.decide for schema-constrained decoding."""

    action: RoutingAction
    # Populated when action is ANALYTICS:
    app_name: str | None = None
    after: datetime | None = None
    before: datetime | None = None
    # Populated when action is WEB — a reformulated query, never raw screen
    # content (ADR 0001):
    web_query: str | None = None


class RoutingResult(BaseModel):
    """The outcome of the routing DAG: the context gathered for the final
    answer, and what (if anything) was escalated."""

    recall: list[RecallResult] = Field(default_factory=list)
    analytics_used: bool = False
    web_query: str | None = Field(
        default=None,
        description="Set iff a web search ran — disclosed to the user",
    )


class RoutingService:
    """Drives the bounded decision DAG of ADR 0006.

    Recall always runs first. The LLM then makes a structured three-way choice
    (answer / analytics / web). Each escalation fires at most once, in the
    LLM's chosen order; after both are spent the flow must answer. At most
    three LLM decisions, never a loop. On a decide() failure the flow falls
    back to ANSWER immediately — never WEB.
    """

    def __init__(
        self,
        *,
        inference: InferencePort,
        storage: StoragePort,
        web_search: WebSearchPort,
    ) -> None:
        self._inference = inference
        self._storage = storage
        self._web_search = web_search

    def route(
        self,
        *,
        question: str,
        recall: list[RecallResult],
        history: list[Message],
    ) -> RoutingResult:
        """Run the bounded decision DAG and return the gathered context."""
        raise NotImplementedError
