"""The assistant service — the top-level answer pipeline."""

from uuid import UUID

from pydantic import BaseModel, Field

from panoptes.domain.ports.inference import InferencePort
from panoptes.domain.ports.storage import StoragePort
from panoptes.domain.recall import RecallResult
from panoptes.services.recall import RecallService
from panoptes.services.routing import RoutingService


class Answer(BaseModel):
    """A reply to a user question, with the provenance behind it."""

    text: str
    sources: list[RecallResult] = Field(default_factory=list)
    web_query: str | None = Field(
        default=None,
        description="The reformulated query sent to web search, if any — "
        "disclosed to the user (ADR 0006)",
    )


class AssistantService:
    """Answers a user question end to end: inject Memory Notes, run recall,
    drive the routing DAG, generate the reply with the LLM, and persist the
    Conversation."""

    def __init__(
        self,
        *,
        storage: StoragePort,
        inference: InferencePort,
        recall: RecallService,
        routing: RoutingService,
    ) -> None:
        self._storage = storage
        self._inference = inference
        self._recall = recall
        self._routing = routing

    def ask(self, *, question: str, conversation_id: UUID | None = None) -> Answer:
        """Answer a question, creating or continuing a Conversation."""
        raise NotImplementedError
