"""Ground truth is consumed only here, after extraction and scoring."""


def evaluate(trajectories: list[dict], ground_truth: dict[str, int]) -> dict:
    # TODO: annotation agreement, AUROC, Brier score, false high-confidence rate.
    # Define the evaluation unit (e.g. final candidate per trace), handle abstentions
    # explicitly, and report AUROC as undefined when only one label class exists.
    raise NotImplementedError("Implement evaluation without leaking labels into extraction.")
