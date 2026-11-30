# Revision — aDeferredReader: TOOL-aDeferredReader-1, the round-4 closing review's blocker

**Serves:** research TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Fix pass now (Recommended)

> Pin both clauses (Recommended)

## The brief

### Goal
Revise `memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md` from rev-7 to rev-8, then build it. The revision closes the one blocker of `memory/builds/aDeferredReader/reviews/2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round4.md` (ids 1 to 4). After it, each of `read_spec_token`'s two clauses has a sub-case that fails when that clause alone is dropped.
- rev-7's `read_spec_token` reads `list(tree_lib.unfenced(text))[:5]`. That is two clauses: it skips fenced lines, and it stops at five lines.
- The `carrier-fenced-header` plant puts its fenced `DEFERRED` status line on raw line 6. The five-line bound alone already keeps that line out.
- So dropping the fence rule (`text.split("\n")[:5]`) leaves the case green, and so does dropping the bound (`list(tree_lib.unfenced(text))`). Only the rev-6 all-lines body reds it.
- Yet `tools/policy/README.md:720` cites the sub-case as the one that reds when the fence rule is dropped.

### Items
1. **The fence rule (spec, then builder).**
   - Move `carrier-fenced-header`'s fenced status line inside the first five raw lines, and keep the unparsed `PARKED` header unfenced.
   - The review's probed layout is `RC_UNIT_HEADER.format(2, "PARKED") + "```\n" + RC_UNIT_HEADER.format(2, "DEFERRED").split("\n\n", 1)[1] + "```\n" + RC_CARRIES`, which puts the `DEFERRED` line on raw line 5.
   - Staged alone, `text.split("\n")[:5]` as the body makes the case print WRONG and the run exit 1.
2. **The five-line bound (spec, then builder).**
   - Add a second `RC_DEFERRED` sub-case whose only unfenced `DEFERRED` header falls on the sixth unfenced line or later, the carrier's real header unparsed.
   - Staged alone, `list(tree_lib.unfenced(text))` as the body, without `[:5]`, makes that case print WRONG and the run exit 1.
   - The README's deferred paragraph cites it as the sub-case for the bound.
3. **The prose (spec, then builder).**
   - Spec §4 and S7 no longer say "the sixth line of the text". They describe the new plants.
   - §5's testing line names the two per-clause breaks.
   - The README cites one sub-case per clause.
4. **The ledger (main loop).** AC7 gains the two per-clause breaks beside the rev-6 revert. Each is staged alone and seen red, then reverted and seen green.

### Acceptance
- `python tools/policy/check_policy.py --fixture reader-coverage-deferred` exits 0 with 0 WRONG. `carrier-fenced-header` and the new bound sub-case each read `red` with `has no reader`.
- With `text.split("\n")[:5]` as `read_spec_token`'s body, uncommitted, `carrier-fenced-header` prints WRONG and the run exits 1.
- With `list(tree_lib.unfenced(text))` as the body, uncommitted, the bound sub-case prints WRONG and the run exits 1.
- With the rev-6 body, both print WRONG.
- `python tools/policy/check_policy.py` exits 0 on the tree with `arm_reader_coverage · 0 finding(s)` and the three dTotalRecall dispositions.

### Gates
The `policy check` leg, `policy fixtures` (`reader-coverage-deferred` run alone), and the full bar (`bash tools/run-gates/run-gates.sh`).

### Non-goals
- Changing `read_spec_token`'s reading, the disposition, its printed line, or which keys it disposes.
- A gate that compares the bound with `gen_build_index.parse_spec_head`'s.
- The review's left-shift suggestion of a per-clause citation check over the README.
- TOOL-aDeferredReader-3, and `tools/memory-tree/gen_build_index.py`, `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`.

### Limitations
Each sub-case plants a carrier in a fixture repository, so it shows the helper's reading of that plant and nothing about the real tree. The staged breaks run from the main loop's scratch driver, one detached worktree per break.

### Reuse
`RC_DEFERRED`'s entry shape, `RC_UNIT_HEADER`, `RC_UNIT_SPEC`, `RC_CARRIES` and `run_reader_deferred`'s finding judge, unchanged. The review record names each fix and its file:line.
