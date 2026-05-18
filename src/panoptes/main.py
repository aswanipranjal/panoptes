"""Composition root — builds the adapter graph, wires the services, starts the
capture thread, and serves the HTTP API.

Single-process MVP (ADR 0005): the capture loop runs as a background thread
inside this process, kept separable so it can become its own daemon later.
"""

import uvicorn

from panoptes.adapters.embedding import OllamaEmbedding
from panoptes.adapters.inference import OllamaInference
from panoptes.adapters.ocr import AppleVisionOcr
from panoptes.adapters.reranker import BgeReranker
from panoptes.adapters.storage import SQLiteStore
from panoptes.adapters.web_search import BraveWebSearch
from panoptes.api.app import create_app
from panoptes.config import load_config
from panoptes.services.assistant import AssistantService
from panoptes.services.capture import CaptureService
from panoptes.services.capture.dedup import FrameDeduplicator
from panoptes.services.capture.deny_list import DenyList
from panoptes.services.capture.macos_source import MacOSScreenSource
from panoptes.services.recall import RecallService
from panoptes.services.routing import RoutingService

API_HOST = "127.0.0.1"
API_PORT = 8000


def main() -> None:
    """Load config, build the adapter graph, wire the services, start the
    capture thread, and serve the HTTP API."""
    config = load_config()

    # Adapters — the only infrastructure-aware objects (ADR 0002).
    storage = SQLiteStore(config.database_path)
    storage.initialize()
    inference = OllamaInference(host=config.ollama.host, model=config.ollama.llm_model)
    embedding = OllamaEmbedding(
        host=config.ollama.host, model=config.ollama.embedding_model
    )
    ocr = AppleVisionOcr()
    reranker = BgeReranker(model=config.reranker_model)
    web_search = BraveWebSearch(api_key=config.brave_api_key or "")

    # Services — orchestrate the ports via constructor injection.
    recall_service = RecallService(
        storage=storage, embedding=embedding, reranker=reranker
    )
    routing_service = RoutingService(
        inference=inference, storage=storage, web_search=web_search
    )
    assistant = AssistantService(
        storage=storage,
        inference=inference,
        recall=recall_service,
        routing=routing_service,
    )

    # Capture — a separable background module (ADR 0005).
    capture_service = CaptureService(
        storage=storage,
        ocr=ocr,
        embedding=embedding,
        deny_list=DenyList(app_names=(), title_patterns=()),
        source=MacOSScreenSource(),
        deduplicator=FrameDeduplicator(
            max_hamming_distance=config.capture.dedup_max_hamming_distance
        ),
        poll_interval_seconds=config.capture.poll_interval_seconds,
    )
    capture_service.start()

    app = create_app(assistant=assistant, capture_service=capture_service)
    try:
        uvicorn.run(app, host=API_HOST, port=API_PORT)
    finally:
        capture_service.stop()
        storage.close()


if __name__ == "__main__":
    main()
