# Fold — dRedeemedHarness: a table row of unit 10's spec that reads as a claim on another build's id

**Serves:** research TOOL-dRedeemedHarness-10
**Caused-by:** TOOL-dRedeemedHarness-10

## The prompt

Condensed from the prompt the reviewing session relayed, which the first brief,
`2026-12-23-prompt-TOOL-dRedeemedHarness-1-brief.md`, holds: carry one build for the HIGH held-red asks
on `tools/unattended/`, each red fixed at its cause.

## The brief

### Goal

FOLD: the close's bar is red on check 13 of the leg `memory hygiene`, because one row of a table in the
spec of `TOOL-dRedeemedHarness-10` opens with an id of the build aFrugalTurnstile. A table row that opens
with an id defines that id for its folder, so two build folders claim one id.

### Items

1. In the table of the design section headed `Arms`, `Cause`, `With the fix`, the row whose first cell is
   the id `-9` of aFrugalTurnstile and then `AC1 to AC3` has that cell reworded so the id comes last:
   `AC1 to AC3 of` and then the id in its backticks. The other two cells stay as they are.
2. One rev bump, `rev-2` to `rev-3`, and one section 9 line saying the row now cites the id rather than
   claiming it, and that no status, criterion label or criterion number moves.

### Acceptance

`python tools/memory-tree/corpus_ids.py --check` prints no `check 13` line naming this build.

### Gates

The writer's own four, over the one spec.

### Non-goals

The status stays CLOSED, and no criterion's label or number moves. No product file is edited, and nothing
is staged or committed.

### Limitations

One writer holds the spec.

### Reuse

None: the reworded cell is given above.
