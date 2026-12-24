# Brief — dSummedRow: build TOOL-dSummedRow-1, the direction-keyed ledger reconcile rule

**Serves:** research TOOL-dSummedRow-1
**Caused-by:** TOOL-dSummedRow-1

## The prompt

> Build TOOL-dSummedRow-1 from its spec, `memory/builds/dSummedRow/spec/2026-12-22-spec-TOOL-dSummedRow-1.md`, as one pass of the unattended run dSummedRow.

The prompt is the main loop's dispatch of one unit; the owner's prompt is `2026-12-22-prompt-TOOL-dSummedRow-1-brief.md`.

## The brief

### Goal
A baseline ledger row both sides of a merge changed resolves by the rule `RECONCILE_RULES` maps its header's direction to (sum, lower or conflict), counted on the driver's audit line, exactly as the spec's section 4 states.

### Items
1. Build the spec's section 4 in `tools/memory-tree/merge-rows.py`, its arms 1l, 1m and the new 1n in `tools/memory-tree/merge-rows.test.sh`, and the README sentence, as its Files touched names.

### Acceptance
The spec's section 6, each criterion observed by a direct call of the driver on the arm's fixture.

### Gates
None in this pass: the main loop runs the pass legs after the commit, and the bar runs once at the close.

### Non-goals
- Run no gate, no `*.test.sh` suite and no self-test: observe each arm by calling `bash tools/memory-tree/merge-rows.sh` directly on its fixture, files under the session scratch.
- Write only `tools/memory-tree/merge-rows.py`, `tools/memory-tree/merge-rows.test.sh`, `tools/memory-tree/README.md`, the spec's status line (the CLOSED flip) and `memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-1-1-acceptance-ledger.md`.
- TOOL-dSummedRow-2's `--check` grades are not this unit's.
- No kit version edit: the lander mints it.
- Commit once, the subject naming TOOL-dSummedRow-1, its final trailer block holding `Pass: TOOL-dSummedRow-1` and `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.

### Limitations
- The spec is READY and INPROGRESS; a mismatch between its goal and criteria is recorded as a deviation record, per `build.divergence` `proceed-recorded`.

### Reuse
- The seams the spec's section 10 names.
- Recall terms used: `merge-rows ledger lower count wins drained beats carried widen shell-role row conflict`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
