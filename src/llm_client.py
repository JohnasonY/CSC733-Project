"""OpenRouter client boundary; no network calls in the template."""
from typing import Protocol


class ExtractorClient(Protocol):
    def complete(self, *, system_prompt: str, user_payload: str) -> str:
        """Return extractor JSON; implement using the selected pretrained model."""
        ...


def create_extractor_client() -> ExtractorClient:
    # TODO: load credentials/model, configure timeout/retries and capture usage/cost.
    raise NotImplementedError("Configure and implement the OpenRouter extractor client.")
