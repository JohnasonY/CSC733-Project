"""Plot each candidate's confidence along the reasoning trajectory."""
from pathlib import Path


def plot_trajectory(history: list[dict], output: Path) -> None:
    # TODO: label x-axis as event index unless measured token offsets exist.
    raise NotImplementedError("Implement confidence trajectory visualization.")
