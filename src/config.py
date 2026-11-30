"""Experiment defaults; live clients and .env loading are future work."""
from dataclasses import dataclass


@dataclass(frozen=True)
class ExperimentConfig:
    processing_mode: str = "offline_full_trace"
    extraction_approach: str = "llm"  # Step 3, approach B
    alpha: float = 1.0
    beta: float = 1.0
    early_stopping: bool = False
    experiment_name: str = "dynamic-confidence"
