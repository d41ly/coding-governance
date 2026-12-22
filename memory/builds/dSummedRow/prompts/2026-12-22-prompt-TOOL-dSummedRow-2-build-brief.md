# Brief — dSummedRow: build TOOL-dSummedRow-2, the --check leg grading every merge=rows registry's reconcile rule

**Serves:** research TOOL-dSummedRow-2
**Caused-by:** TOOL-dSummedRow-2

## The prompt

> Build TOOL-dSummedRow-2 from its spec, `memory/builds/dSummedRow/spec/2026-12-22-spec-TOOL-dSummedRow-2.md`, as one pass of the unattended run dSummedRow.

The prompt is the main loop's dispatch of one unit; the owner's prompt is `2026-12-22-prompt-TOOL-dSummedRow-1-brief.md`.

## The brief

### Goal
The driver's `--check` leg reds a ledger direction with no reconcile rule, a rule for no direction, and a tracked `merge=rows` path the driver would merge by no declared rule, exactly as the spec's section 4 states.

### Items
1. Build the spec's section 4 in `tools/memory-tree/merge-rows.py` (`cmd_check`) and its arms in `tools/memory-tree/merge-rows.test.sh`, as its Files touched names, over TOOL-dSummedRow-1's `RECONCILE_RULES` as committed at e424d79c08.

### Acceptance
The spec's section 6, each criterion observed by a direct call of the driver on the arm's fixture.

### Gates
None in this pass: the main loop runs the pass legs after the commit, and the bar runs once at the close.

### Non-goals
- Run no gate, no `*.test.sh` suite and no self-test: observe each arm by calling `python tools/memory-tree/merge-rows.py --check` directly, against the tree and against a fixture tree, files under the session scratch.
- Write only `tools/memory-tree/merge-rows.py`, `tools/memory-tree/merge-rows.test.sh`, `memory/map/generated/symbols.json` (re-rendered by `gen_map.py --write`), the spec's status line (the CLOSED flip) and `memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-2-1-acceptance-ledger.md`.
- TOOL-dSummedRow-1's reconcile rules are not this unit's to change; a fault found in them is a deviation record.
- No kit version edit: the lander mints it.
- Commit once, the subject naming TOOL-dSummedRow-2, its final trailer block holding `Pass: TOOL-dSummedRow-2` and `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.

### Limitations
- The spec is READY and INPROGRESS; a mismatch between its goal and criteria is recorded as a deviation record, per `build.divergence` `proceed-recorded`.

### Reuse
- The seams the spec's section 10 names.
- Recall terms used: `merge-rows ledger lower count wins drained beats carried widen shell-role row conflict`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
