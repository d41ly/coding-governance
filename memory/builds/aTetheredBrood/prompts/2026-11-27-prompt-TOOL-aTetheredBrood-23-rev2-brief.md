# Brief — TOOL-aTetheredBrood-23 rev-2: the builder's divergence, AC4 and the files touched

**Serves:** research TOOL-aTetheredBrood-23
**Caused-by:** TOOL-aTetheredBrood-23

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D2 The catalogue is a permanent gate leg.

## The brief

### Goal
Revise `spec/2026-11-27-spec-TOOL-aTetheredBrood-23.md` to rev-2 so a builder can build it as written. The builder of run `wf_c274aec6-10d` stopped on a divergence and wrote nothing. Its two findings are the items below.

### Items
1. AC4 cannot pass. `grep -n 'check_handoffs()' tools/process-monitor/leak_shapes.py` matches two lines: the call inside `main` and the definition `def check_handoffs():`. The arm takes no argument, so it prints two lines, not one. Restate AC4 so it holds over the S2 design as it stands, without adding a parameter no caller passes. For example, it can name both lines, or grep the call's own text.
2. Section 4's files-touched estimate names only `tools/process-monitor/leak_shapes.py` and the acceptance ledger. The pass commit also writes `memory/map/generated/symbols.json`, regenerated in the same commit as the new function `check_handoffs`. It also writes the spec's own Status cell and the rendered `memory/builds/aTetheredBrood/README.md`. Name them.

### Acceptance
- AC4 as revised prints what it says over the S2 design: the grep, run over the design's text, matches the lines AC4 names and no others.
- Section 4 names every path the pass commit writes.
- The Revision log has a rev-2 entry naming both items.

### Gates
The spec-format check.

### Non-goals
- Any change to S1, S2, the design's code, or AC1, AC2, AC3 and AC5.
- Any other unit's spec.
