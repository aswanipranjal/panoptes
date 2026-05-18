"""Typed, structured errors.

Every error carries a stable string `code` and contextual metadata so failures
can be logged and surfaced consistently.
"""

from typing import Any


class PanoptesError(Exception):
    """Base class for all Panoptes errors."""

    code: str = "PANOPTES_ERROR"

    def __init__(self, message: str, **context: Any) -> None:
        super().__init__(message)
        self.message = message
        self.context: dict[str, Any] = context

    def __str__(self) -> str:
        if not self.context:
            return self.message
        return f"{self.message} ({self.context})"


class StorageError(PanoptesError):
    """A failure in the storage adapter."""

    code = "STORAGE_ERROR"


class InferenceError(PanoptesError):
    """A failure calling the language model."""

    code = "INFERENCE_ERROR"


class DecisionParseError(InferenceError):
    """The LLM's structured routing decision could not be parsed or validated
    (ADR 0006). Routing falls back to answering locally."""

    code = "DECISION_PARSE_ERROR"


class EmbeddingError(PanoptesError):
    """A failure producing embedding vectors."""

    code = "EMBEDDING_ERROR"


class OcrError(PanoptesError):
    """A failure extracting text from a captured image."""

    code = "OCR_ERROR"


class RerankerError(PanoptesError):
    """A failure re-ranking recall results."""

    code = "RERANKER_ERROR"


class WebSearchError(PanoptesError):
    """A failure performing the web-search escalation."""

    code = "WEB_SEARCH_ERROR"
