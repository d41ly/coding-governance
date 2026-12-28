# Spec brief — TOOL-aHonedEdge-16: the improvement step picks by the plain order

**Serves:** research TOOL-aHonedEdge-16
**Caused-by:** TOOL-aHonedEdge-4

## The prompt

> open the build, run it unattended.

— the owner, 2026-12-27, on the whole build. This unit is the consequence of the trial of TOOL-aHonedEdge-4, set in
`memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-4-regrade-brief.md` before the verdicts: the aimed look
loses, so the plain one is the default.

## The brief

### Goal
The improvement step looks at the files the plain order picks, and measures nothing before it. A small unit, Tier-1, order 11,
base a030d58b, with a micro-spec at `memory/builds/aHonedEdge/spec/2026-12-28-spec-TOOL-aHonedEdge-16.md`.

### Items
1. `run_open` in `tools/improve/improve.py` picks with the order `plain`, and the improver's task is the one for that order.
2. The default of `--order` in `tools/improve/measure.py`, and of `measure_range`, is `plain`. `--order aimed` stays: it is the reading a person asks for, and the trial turned on how two commits were counted, so it is no evidence for deleting it.
3. What only the aimed order used inside the step goes, where nothing else reads it. The spec looks at the budget argument of `open` for this.
4. `tools/improve/README.md`, `help/improve.md` and `tools/improve/selftest.py` say and test what the step does now. The pages name the trial's result in one sentence, with how thin it is: two looks at three builds, and a result that turned on how two commits were counted.

### Acceptance
A step opened in the self-test's bench has a record and a task of the plain order, and runs no command of a picked file. `measure.py` without `--order` prints the plain table, and with `--order aimed` what it prints today. An arm for the order in `run_open` is seen red with the old value.

### Gates
Memory hygiene, the spec tokens, the lexicon's naming predicates and writing practice over the spec. The held leg `improve selftest` waits for the owner's typed opt-in, so its arms are observed by direct calls.

### Non-goals
`tools/improve/prove.py` and every proof; a policy key or a flag; the trial's own script, which names an order of its own and is a record; any other spec.

### Limitations
The trial's result record is still being written: the spec names the regrading brief, not a figure of the result.

### Reuse
`measure.ORDERS`, `improve.INSERTS` and `improve.render_task` hold both orders already; nothing new is built.
