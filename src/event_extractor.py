"""Offline approach B: extract ordered events from a complete saved trace."""
from dataclasses import dataclass
from pathlib import Path
from typing import Literal
from .llm_client import ExtractorClient

EventType = Literal["discovery", "confirmation", "contradiction", "repetition", "retraction"]


@dataclass(frozen=True)
class ReasoningEvent:
    event_type: EventType
    method_id: str | None
    method_description: str
    candidate_answer: int | None
    invalidated_method_id: str | None
    supporting_quote: str


def load_prompt() -> str:
    return Path(__file__).with_name("prompts").joinpath("event_extraction.txt").read_text()


def extract_events(
    *, question: str, reasoning_text: str, client: ExtractorClient,
) -> list[ReasoningEvent]:
    # TODO: send the question and entire saved reasoning content in one request.
    # Check model context limits first; fail clearly rather than silently truncate.
    # Validate JSON against templates/event.schema.json, then validate events in
    # order: exact source quotes, AIME integers 0..999, stable method IDs and
    # retractions targeting earlier events. Keep withdrawn methods in the ledger.
    # Never include ground truth or ask the extractor to assign confidence.
    raise NotImplementedError("Implement full-trace LLM extraction and validation.")
