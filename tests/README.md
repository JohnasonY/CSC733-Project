# Behavioral tests to implement with the corresponding modules

- One discovery for 42 yields 2/3; a distinct confirmation yields 3/4.
- Repetition or repeated processing of the same method does not add support.
- A third method yielding 36 lowers 42's score to 3/5; retracting it restores 3/4.
- Tied support and empty evidence produce no best answer.
- Unknown retraction targets and conflicting method-ID reuse are rejected.
- Candidate 0 is valid; booleans, fractional numbers and answers outside 0..999 are rejected.
- Non-JSON responses, missing fields and fabricated supporting quotes are rejected.
- Ordered events from a complete reasoning trace produce ordered snapshots.
- Ground-truth labels never enter extractor payloads or confidence calculations.
- Full reasoning content is passed intact; over-context inputs fail without truncation.
- Events preserve source order; missing token offsets remain null.
- AUROC with only one correctness class is reported as undefined.
