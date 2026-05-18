"""The /v1/ask endpoint — the recall-and-answer entry point."""

from fastapi import APIRouter

from panoptes.api.schemas import AskRequest, AskResponse

router = APIRouter(prefix="/v1", tags=["ask"])


@router.post("/ask", response_model=AskResponse)
def ask(request: AskRequest) -> AskResponse:
    """Answer a natural-language question about the user's history.

    Runs the routing DAG of ADR 0006 and returns the answer with its sources.
    A single request — any web escalation is disclosed in the response.
    """
    raise NotImplementedError
