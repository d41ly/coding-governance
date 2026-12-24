# Landed guard and interrupt case: what specs 50 and 51 owe over units 48 and 49 as built

**Serves:** research TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51
**Caused-by:** TOOL-dFurnishedOrders-48

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The main loop read specs 50 and 51 against `tools/govkit/`, `tools/check-spec-tokens.py` and `tools/roles/` after units 48 and 49 landed there, and found the rows below.

## The brief

### Goal

Correct `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-50.md` and `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-51.md` against the code units 48 and 49 landed, twelve rows:

- `seam` (50 S1, AC1, Edges, section 10, New arm): unit 48 built no `check_selftest_guard_coverage`. The required set is `derive_apply_inputs(gov_root, reg)` of `tools/govkit/selftest.py`, joined into `check_selftest_guard_inputs` (unit 48 S16, F8). Restate S1 as an edit of that function, and AC1 over it and over the line it prints.
- `homes` (50 S1, the table of section 4, F2): derive the kept and dropped homes from the descriptors at that commit, and drop the dated count. Say which rows of the `[[exempt_leg]]` declaration go when a home is dropped, and which exact rows under it stay.
- `factory` (50 S1, AC1, Edges, Rollout, Files touched): `tools/run-gates/leg_factory.py` is built, so every hand-edit branch and its ledger line go.
- `broad` (50 S2, AC2, the second paragraph of its goal's effects, Alternatives): the counts moved. Over `tools/gate-legs.json` as landed, `{prefix}/hooks/` is not broad, and `{prefix}/workflows/`, a home S1 keeps, passes `BROAD_LEG_FLOOR` only with the `govkit selftest` row's own home row. So S2 fails as authored over the homes S1 keeps. Decide by the M3 rung order how that home is covered without leaving the guards join, for example by exact rows, as unit 48 S18 covers a flat source.
- `reach` (50 S3, S4, AC3, the table of section 4): the reach is every guards hit the whole-tree checker leaves unwaived, not the home rows alone: unit 48 S18's exact rows hit too, and a guard row an earlier unit of this build added to `spawn-guard self-test` hits specs of aOrientedCast and aScoutedSeam. Read it from `python tools/check-spec-tokens.py` run whole. State the population by that rule and carry no dated table as the authority.
- `waivers` (50 S5, S6, AC3, AC4, section 4 Inventory, F1): the waiver file is a ledger now. A row is added by `python tools/memory-tree/ratchet.py widen spec-token-waivers`, which writes the widen record itself, and a stale row leaves by the ledger's own shrink. The checker names stale rows today. Say what of S6's deviation record is left beside a widen record, give that record no number, since the record door mints it, and keep the `Decided:` trailer the build README's fork rule asks for.
- `asks` (50 S5, AC4): an ask is filed by `python tools/memory-tree/gov_record.py new ask`, which mints the id. Say how its SEV and KEEP rows are written today, by reading that door and this build's `BACKLOG.md`.
- `stub` (51 S1, AC1): held in the `interrupt` case of arm 75, whose Python stub writes `os.getpid()` and whose case compares it with the `Popen` pid. Say what of the named failure is left.
- `liveness` (51 S2, F1, section 4, section 10): the case reads the child through its own `Popen` handle with `poll()`, on both platforms. A handle names the kill's own target and cannot meet a reused pid, so loading `tools/run-gates/measure_legs.py` buys nothing. Say so, or name what the handle cannot show that S2 needs.
- `first-call` (51 S3): the patched wait acts on its first call alone, waits for the pid file and polls the child after the interrupt. Say what is left: which failure is named, and what each prints.
- `break` (51 S4, S5, AC2): a no-op `run_tree_kill` leaves the child running, and the case ends it through the handle after the verdict. Say whether both stand by the landed code, and what the pass still observes.
- `claims` (both, Edges, section 4 Migration, Rollout, Files touched; 50 F4, 51 F3, section 10): the lander mints every kit version, so a pass moves none. The units both forks call unbuilt are built. Every line citation becomes a symbol. A demand that a built unit's ledger answer a criterion AMENDED stays only where that criterion no longer reads true.

### Items

1. Check each row against the code at commit `c5a6a3a28e` before you edit, with `git show c5a6a3a28e:<path>`. Where the row is wrong, leave the text and return the row under `refused` with the line that shows it.
2. State each scope item of both specs as what is left to build over that commit. An item the landed code already holds keeps its label and says in one sentence that the pass owes its observation alone.
3. Read every other claim against that commit and correct what it contradicts: Edges, section 4, Files touched, the criteria, the leg line, the `New arm:` lines and section 10. Cite by symbol, not by line. Drop a pinned count nothing observes. `tools/codebase-map/reuse_lookup.py` is retired, so a section that quotes a run of it says what was found instead.
4. Where the code or the goal does not decide a behaviour, pick it by the build method's M3 rung order and write the pick as a fork record in section 8. A pick that would undo a fork of units 41 to 49 yields to that fork.
5. One rev bump and one revision-log line per spec. The status word stays as it is, and so do scope labels, criterion labels and numbers. Add no new criterion; a criterion's text follows the item it observes, and is red before the unit is built or says which held item it observes.
6. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. The hands-off bullets to later units of this build stay, their ids and unit names unchanged.
7. The two units are built side by side in separate worktrees, so they share no write path but the generated ones.
8. A probe runs over a scratch copy under `C:/Temp/claude/s/790062451389/scratchpad`, never over this worktree: check the directory a command writes in before it runs.
9. Edit the two spec files only, commit nothing and render no index: the main loop does both.
10. Put your `establishes` rows, or none, as `- ` lines of a `## Establishes` section after the JSON and not in it: until this build lands, the stop hook reads main's role catalogue, which refuses that field inside the JSON.

### Acceptance

Every row is corrected or returned under `refused`, every scope item of both specs says what its pass has left to build, no section still states what a corrected row replaced, and `python tools/check-spec-tokens.py --spec <path>` exits 0 for each.

### Gates

The spec-token check of the acceptance. The bar runs once, at the close.

### Non-goals

No code, no new scope item or criterion, and no other spec.

### Limitations

Items 7, 8 and 9.
