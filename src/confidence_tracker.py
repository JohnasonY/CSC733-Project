"""Deterministic evidence tracking; the extractor never assigns confidence."""
from .event_extractor import ReasoningEvent


class ConfidenceTracker:
    def __init__(self, alpha: float = 1.0, beta: float = 1.0):
        if alpha <= 0 or beta <= 0:
            raise ValueError("Smoothing parameters must be positive.")
        self.alpha = alpha
        self.beta = beta
        self.evidence: dict[str, int] = {}

    def apply(self, event: ReasoningEvent) -> None:
        # TODO: distinct methods get one vote; repetitions do not change evidence.
        # Retractions remove the targeted method. Reject unknown targets and
        # conflicting reuse of a method ID rather than silently replacing evidence.
        raise NotImplementedError("Implement event application and ledger validation.")

    def snapshot(self) -> dict:
        # TODO: per-candidate score = (support + alpha) / (total + alpha + beta).
        # Empty evidence and a tied best answer must yield best_answer=None.
        # Retain per-candidate scores on ties and copy evidence into each snapshot.
        raise NotImplementedError("Implement deterministic confidence snapshots.")
