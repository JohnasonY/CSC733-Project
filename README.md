# Dynamic confidence system — CSC733

Templates for offline confidence analysis of saved GPT-OSS-20B reasoning traces,
based on the [shared project plan](https://chatgpt.com/s/t_6b0df73f41408191b2ab6a75000c8d4a).
Step 3 uses **approach B**: a separate pretrained LLM extracts an ordered list of
events from the **entire reasoning content in one request**. Python then replays
those events to calculate confidence. There is no segmentation or online stopping.

## Structure

```text
confidence_system/
├── main.py
├── llm_client.py
├── event_extractor.py
├── confidence_tracker.py
├── evaluator.py
├── visualizer.py
├── config.py
└── prompts/
    └── event_extraction.txt
```

`event_extractor.py` owns the event contract and prompt loader. `main.py` will
coordinate loading saved traces, extraction, event replay and optional MLflow
logging. The project uses a Python namespace package, so no `__init__.py` is needed.
Supporting JSON templates live in `templates/`; local traces, annotations and
separate evaluation labels belong in `data/`. Generated artifacts go in `results/`.
`tests/README.md` lists behavioral checks for future implementation.

## Setup

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[api,experiments,dev]'
cp .env.example .env
confidence-system --show-config
```

Without installation, inspect defaults with:

```sh
python3 -m confidence_system.main --show-config
```

Choose `EXTRACTOR_MODEL` and add your OpenRouter key locally when ready. The
scaffold does not load `.env`, call APIs or run experiments yet. Unfinished
operations raise `NotImplementedError`. Dependencies are optional and not locked.
All sample records are synthetic format examples, not experimental results.

## Offline workflow to implement

1. Manually annotate saved pilot traces using the annotation template.
2. Implement and test the evidence ledger and smoothed confidence formula.
3. Send each original question and its complete reasoning text to the extractor.
   Check context limits; reject oversized input rather than silently truncating it.
4. Validate and replay extracted events in source order, saving a snapshot per event.
5. Evaluate against separately stored ground truth and plot by event index.
   Log parameters, model/prompt versions, usage and artifacts to MLflow if needed.

Ground truth is used only in evaluation. The extractor must not solve the problem,
assign confidence or rewrite earlier events using later conclusions. Preserve raw
extractor responses for audits. No regex extraction fallback is planned.

## Confidence contract

Use `(support + alpha) / (active_derivations + alpha + beta)` with alpha=beta=1.
Count each distinct active method once; repetitions add no votes. Retractions
remove invalidated evidence. Return no best answer for empty evidence or a tie,
and preserve per-candidate scores. These are heuristic support scores, not
calibrated correctness probabilities or a distribution over candidates.

Use event index for trajectories; include token positions only when measured.
Local data, results, credentials and MLflow artifacts are excluded from Git.
