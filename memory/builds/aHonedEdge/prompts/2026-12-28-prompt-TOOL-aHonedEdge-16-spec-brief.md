# Spec brief — TOOL-aHonedEdge-16: the improvement step picks by the plain order

**Serves:** research TOOL-aHonedEdge-16
**Caused-by:** TOOL-aHonedEdge-4

## What it is

The consequence of the trial of TOOL-aHonedEdge-4, set in
`memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-4-regrade-brief.md` before the verdicts: the aimed look
loses, so the plain one is the default. A small unit, Tier-1, with a micro-spec.

## What it has to do

1. `run_open` in `tools/improve/improve.py` picks with the order `plain`, and the improver's task is the one for that order.
2. The default of `--order` in `tools/improve/measure.py`, and of `measure_range`, is `plain`. `--order aimed` stays: it is the
   reading a person asks for, and the trial was decided by one commit, so it is not evidence for deleting it.
3. What only the aimed order used inside the step goes, where nothing else reads it. The spec looks at the budget argument of
   `open` for this.
4. `tools/improve/README.md`, `help/improve.md` and the self-test say and test what the step does now. The pages name the
   trial's result in one sentence, with how thin it is: two looks at three builds, decided by one commit.

## Limits

- `tools/improve/prove.py` is not touched, and no proof changes.
- No new policy key and no new flag.
- The trial's own script calls `measure_range` with an order of its own; it is a record, and it is not edited.

## Acceptance to spec

A step opened in the self-test's bench has a record and a task of the plain order, and measures nothing. `measure.py` without
`--order` prints the plain table, and with `--order aimed` what it prints today. An arm for the order in `run_open` is seen red
with the old value.
