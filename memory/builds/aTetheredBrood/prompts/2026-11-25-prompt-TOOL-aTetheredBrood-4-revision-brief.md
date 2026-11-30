# Revision brief — TOOL-aTetheredBrood-4, and the same statement in units 5 and 6

**Serves:** research TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6
**Caused-by:** TOOL-aTetheredBrood-4

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - G1 Prevent: gov offers a safe bounded wait, and the known leaking idioms are refused before they run, with a message naming the replacement. Cover the main loop, role agents, unattended runs, workflows, gate legs and the kits' own scripts.

## The brief

### Goal
The builder of unit 4 returned, verbatim: "DIVERGENCE: spec section 4 Rollout, and Files touched under it, say the map's generated files are regenerated once by the main loop after the order-1 group and are in neither unit's write set. The pre-commit hook does not allow that. Its derived leg `codebase-map coverage + freshness` refused this unit's commit with `STALE symbols.json`, because a new .js and a new .py add symbols. The only ways past it are a path outside the declared write set or --no-verify."

### Items
1. Spec 4: §4 Rollout and Files touched say the unit regenerates `memory/map/generated/symbols.json` by `gen_map.py --write` in its own commit, and that two concurrent passes each do and the merge tool re-renders it. The same for `memory/builds/aTetheredBrood/README.md`, rendered by the hook.
2. Spec 4: `memory/project/shell-role.txt` is widened by the main loop in a records commit after the pass, since `scratch-guard.test.sh` grows; §7's leg line names the leg that grades it.
3. Spec 4: §4 states the two readings the builder took (a nested body's R2 heads are read from the segment that holds it; a following tail inside a substitution is both an R1 and an R2 hit in the scan and `checkLeak` answers R1), that `setsid`'s own options are stepped, that `wait.py` refuses a non-finite bound, and the limit that an apostrophe inside a shell comment shifts the shared quoted-text view. The guard of the suite's leg names `wait.py` and `census.py` where the new arms read them, so `tools/govkit/registry.toml` and the rendered `tools/gate-legs.json` join Files touched.
4. Specs 5 and 6: the same correction of the map sentence, and Files touched gains the regenerated file where the unit adds symbols. Nothing else in either moves.

### Acceptance
Each revised spec carries a rev bump and a revision-log line naming this record, and passes the spec-format check; no acceptance criterion's meaning moves.

### Gates
The spec-format check over the three specs.

### Non-goals
Any other change of design, scope or acceptance. Unit 2's spec, whose builder is running. Any code.

### Limitations
C1 to C9 of the build's prompt. `memory/project/shell-role.txt` is never typed by hand: its widen door writes it.

### Reuse
The recorded patch of unit 4 stays in the session scratchpad and is applied by the next dispatch.
