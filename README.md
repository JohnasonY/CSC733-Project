# Dynamic confidence system — CSC733

Templates for offline confidence analysis of saved GPT-OSS-20B reasoning traces,
based on the [shared project plan](https://chatgpt.com/s/t_6b0df73f41408191b2ab6a75000c8d4a).
Step 3 uses **approach B**: a separate pretrained LLM extracts an ordered list of
events from the **entire reasoning content in one request**. Python then replays
those events to calculate confidence. There is no segmentation or online stopping.

## Structure

```text
CSC733-Project/
├── src/
│   ├── main.py
│   ├── llm_client.py
│   ├── event_extractor.py
│   ├── confidence_tracker.py
│   ├── evaluator.py
│   ├── visualizer.py
│   ├── config.py
│   └── prompts/
│       └── event_extraction.txt
├── data/
│   ├── raw/
│   ├── annotations/
│   └── ground_truth/
├── templates/
│   ├── trace.example.json
│   ├── annotation.example.json
│   ├── event.schema.json
│   ├── trajectory.example.json
│   └── ground_truth.example.json
├── results/
├── tests/
│   └── README.md
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

### Module responsibilities

| File | Responsibility |
| --- | --- |
| `src/main.py` | Entry point; currently displays configuration. Will coordinate offline experiments and optional MLflow logging. |
| `src/llm_client.py` | Interface for the pretrained extractor; OpenRouter requests, retries and usage tracking remain to be implemented. |
| `src/event_extractor.py` | Defines `ReasoningEvent`, loads the prompt, and provides the full-trace extraction interface. JSON and event validation remain to be implemented. |
| `src/confidence_tracker.py` | Template for maintaining active evidence and calculating deterministic confidence scores. |
| `src/evaluator.py` | Template for comparing extracted events and confidence scores with annotations and ground truth. |
| `src/visualizer.py` | Template for plotting confidence trajectories by event index. |
| `src/config.py` | Experiment defaults, including offline processing, LLM extraction and smoothing parameters. |
| `src/prompts/event_extraction.txt` | Instructions for extracting chronologically ordered events without solving the problem or assigning confidence. |

### Data and supporting files

- `data/raw/`: saved reasoning traces and their original questions.
- `data/annotations/`: manually labeled events for evaluating extraction.
- `data/ground_truth/`: answer labels used only during evaluation.
- `templates/`: synthetic JSON examples and the extractor response schema.
- `results/`: generated events, confidence histories, metrics and plots.
- `tests/README.md`: planned behavioral checks; automated tests are not implemented yet.
- `.env.example`: placeholders for OpenRouter credentials, model selection and MLflow settings.
- `pyproject.toml`: project metadata and optional dependency groups.

## Setup and current status

Requires Python 3.10 or newer. Run commands from the repository root:

```sh
python3 -m venv .venv
source .venv/bin/activate
cp .env.example .env
python3 -m src.main --show-config
```

Configuration inspection uses only the Python standard library. Run `src.main` as
a module so its relative imports resolve; do not run `python src/main.py` directly.
The current directory works as a namespace package without an `__init__.py`.

The scaffold does not load `.env`, call APIs or run experiments yet. Choose an
`EXTRACTOR_MODEL` and add your OpenRouter key locally when implementing live
extraction. Unfinished operations raise `NotImplementedError`.

**Packaging note:** `pyproject.toml` still targets the former `confidence_system`
package in its package discovery, prompt data and console entry point. Those
settings need to be aligned with `src/` before using an installed
`confidence-system` command. For now, use the module command above. Optional
dependency groups are declared for API access, experiments and development;
dependencies are not locked.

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

Full-trace extraction can be influenced by later conclusions. Its trajectories
represent reconstructed confidence, not validated real-time confidence; compare
extracted events with manual annotations to assess this limitation.

Use event index for trajectories; include token positions only when measured.
Local data, results, credentials and MLflow artifacts are excluded from Git.
