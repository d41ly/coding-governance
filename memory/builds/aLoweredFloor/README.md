---
slug: aLoweredFloor
opened: 2026-12-02
ids: TOOL-aLoweredFloor-1 TOOL-aLoweredFloor-2 TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7 TOOL-aLoweredFloor-8 TOOL-aLoweredFloor-9 TOOL-aLoweredFloor-10 TOOL-aLoweredFloor-11 TOOL-aLoweredFloor-12
---

# aLoweredFloor — the merge bar's five costliest causes, cut for the same end outcome

## The problem this build exists to solve

The push-shaped merge bar is bound by its longest leg, not by its work: aDietedBar's measurement
names the leg, the wall and the regime, and its plan ranks the levers. The owner has ruled the two
costliest legs' times unacceptable and asked for the plan's first five levers, each for the same
end outcome. Earlier speed mechanisms shipped dark or stopped firing with nobody told, so a
mechanism counts here only when a real bar's own output shows it acting.

## Expected improvements

- The acceptance matrix and the history legs stop setting the push bar's wall, with every verdict
  and failing row they return today still returned at the push.
- A leg whose declared inputs did not move reuses its verdict, and a moved input always re-runs it.
- `leak shapes` and `spawn budget` pass inside the pool and under an agent, by the same check.
- A full bar skips a leg proven a strict subset of a parent that runs in that bar.

## Detriments if this is not built

- The push boundary keeps being overridden, so main keeps landing ungated.
- The bar stays floor-bound, and no other lever of the plan can move its wall.

## Build-level rules

- **Same end outcome.** For every input a leg grades today, the changed bar returns the same
  verdict and the same failing rows at the same tier. A hold, guard, skip, exemption, waiver,
  registry growth, raised ceiling or loosened assertion is not that, and is asked of the owner with
  its evidence. The one skip this build adds is unit 6's, and only for a pair proven by test.
- **Fires, or it is open.** A mechanism is on by default, or its switch and the measurement it
  waits on are listed under Parked decisions.
- **Units 1 and 2 are not built here.** The design session built both levers at their cause on
  `branch/two-leg-speed-design-d51d7c`, as `TOOL-aHonedLegs-3` and `TOOL-aHonedLegs-4`, on the
  owner's instruction quoted in that build's brief. Whole-history grading stays at the push.
- **Nothing lands.** Commits stay on `branch/bar-levers-build-50ceb5`; merging and pushing `main`
  need the owner's explicit ask.
- **Slow suites run only on the owner's typed opt-in** for this session (`help/slow-suites.md`); a
  suite that did not run is reported as not run.
- **No bar, pass leg or suite runs while another bar holds the node.**
- **Spec classification at opening:** all six units MISSING.
- **Owner rulings, 2026-12-02.** Reuse extends to unguarded legs through authored path sets, each proven (unit 7). Lineage reuse takes no soundness sample. The fork counter may strip the agent marker from the commands it traces (unit 5); the opt-in block itself is untouched. Each answer is quoted in `prompts/2026-12-02-prompt-TOOL-aLoweredFloor-3-revision.md`.
- **Owner rulings, 2026-12-03.** The `check-unattended` fork ceiling rises to the honest 834 (`build/2026-12-03-build-TOOL-aLoweredFloor-5-widen-1.md`). The slow suites stay owed. Every open finding of the closing review is fixed now, by units 8 to 10 and the revisions of specs 3 and 7. The shell ratchets clear by moving the runner's new logic to Python (unit 12) and widening the test suites' rows. Unit 7 stays off, tracked as `TOOL-aLoweredFloor-11` in `BACKLOG.md`. Landing waits for the fixes and a new bar. Each answer is quoted in the brief it caused under `prompts/`.
- **Owner rulings after the fifth bar, 2026-12-03.** The branch merges and pushes now, on the fifth bar's RED. The runner's and the pre-push suite's shell rows are widened to their measures (`build/2026-12-03-build-TOOL-aLoweredFloor-12-widen-3.md`). The slow suites stay owed, so units 3, 5, 6 and 7 stay INPROGRESS and `drift-audit records` stays red until they run.

## Parked decisions

- Levers 1 and 2 reached this branch by the merge `ffa5a4486` of
  `refs/heads/branch/two-leg-speed-design-d51d7c`, on the owner's ask of 2026-12-03.
- Unit 7's path sets are built and off: none of its 14 candidate legs can be proven, since each is
  red or starts a git form the trace does not admit. Admitting more forms is the owner's, filed as
  `TOOL-aLoweredFloor-11` in `BACKLOG.md`, with
  `build/2026-12-03-build-TOOL-aLoweredFloor-7-2-acceptance-ledger.md` as its evidence.
- The suite arms units 3, 5, 6 and 7 added ran on 2026-12-04, on the owner's typed
  `slow suites: all`, and each unit's acceptance ledger records its run. Units 3, 5 and 7 closed on
  them. The evidence, gov canary and govkit suites each print reds that main `6dbd38193` prints too.
  The govkit suite stops before unit 7's AC7 arm on both trees, so that arm was run alone. The
  suites' walls were not captured, so their budget rows are not remeasured.

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| — | `TOOL-aLoweredFloor-1` | not built here: lever 1 is `TOOL-aHonedLegs-4` on the design session's branch |
| — | `TOOL-aLoweredFloor-2` | not built here: lever 2 is `TOOL-aHonedLegs-3` on the design session's branch |
| 3 | `TOOL-aLoweredFloor-3` | input-keyed verdict reuse for legs with a declared read set |
| 4 | `TOOL-aLoweredFloor-4` | `leak shapes` made safe beside its pool neighbours |
| 5 | `TOOL-aLoweredFloor-5` | `spawn budget` measuring an entry point that is not refused under an agent |
| 6 | `TOOL-aLoweredFloor-6` | a full bar skips a `scope_of` child proven a strict subset of its running parent |
| 7 | `TOOL-aLoweredFloor-7` | a key-only path set under `reads` for unguarded legs, each set proven, so their verdicts reuse too |
| 8 | `TOOL-aLoweredFloor-8` | `--scope-prove` runs its clone clean, bounds every leg it runs, and contains every write it plants |
| 9 | `TOOL-aLoweredFloor-9` | `--prove-paths` counts every read it cannot see as a gap, and its refusing side is gated |
| 10 | `TOOL-aLoweredFloor-10` | the runner's path and scope reasons are one closed set, each checked, and its record counts what it scoped |
| 12 | `TOOL-aLoweredFloor-12` | the runner's new key, scope and path-read logic moves to Python, and the suites fork no process for builtin work |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 9 unit(s) · node a · opened 2026-12-02 · streams tooling
ids TOOL-aLoweredFloor-1 TOOL-aLoweredFloor-2 TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7 TOOL-aLoweredFloor-8 TOOL-aLoweredFloor-9 TOOL-aLoweredFloor-10 TOOL-aLoweredFloor-11 TOOL-aLoweredFloor-12

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aLoweredFloor-3 — a guarded leg's verdict is keyed on its own row, its entry point and its declared paths, and lineage reuse no longer dies when another leg's row moves](spec/2026-12-02-spec-TOOL-aLoweredFloor-3.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-04 |
| [TOOL-aLoweredFloor-4 — the leak shapes leg reads its broken copy over the row's own members, so the launcher above the bar no longer decides three cases](spec/2026-12-02-spec-TOOL-aLoweredFloor-4.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-02 |
| [TOOL-aLoweredFloor-5 — the fork counter measures the same entry point whoever runs it](spec/2026-12-02-spec-TOOL-aLoweredFloor-5.md) | 3 | 2 | CLOSED | rev-3 | 2026-12-04 |
| [TOOL-aLoweredFloor-6 — a bar skips a `scope_of` child while its proven parent executes in the same run](spec/2026-12-02-spec-TOOL-aLoweredFloor-6.md) | 4 | 2 | CLOSED | rev-2 | 2026-12-04 |
| [TOOL-aLoweredFloor-7 — an unguarded leg declares a proven path set under `reads`, and its verdict is keyed on those paths in place of the whole tree](spec/2026-12-02-spec-TOOL-aLoweredFloor-7.md) | 5 | 2 | CLOSED | rev-2 | 2026-12-04 |
| [TOOL-aLoweredFloor-8 — `--scope-prove` runs its clone clean, bounds every leg it runs, and contains every write it plants](spec/2026-12-03-spec-TOOL-aLoweredFloor-8.md) | 6 | 2 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aLoweredFloor-9 — `--prove-paths` counts every read it cannot see as a gap, and its refusing side is gated](spec/2026-12-03-spec-TOOL-aLoweredFloor-9.md) | 7 | 2 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aLoweredFloor-10 — the runner's path and scope reasons are one closed set, each checked, and its record counts what it scoped](spec/2026-12-03-spec-TOOL-aLoweredFloor-10.md) | 8 | 2 | CLOSED | rev-1 | 2026-12-03 |
| [TOOL-aLoweredFloor-12 — the runner's new key, scope and path-read logic moves to Python, and the suites fork no process for builtin work](spec/2026-12-03-spec-TOOL-aLoweredFloor-12.md) | 9 | 2 | CLOSED | rev-1 | 2026-12-03 |
<!-- /gen:build-units -->

Records: 37 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7 TOOL-aLoweredFloor-10 TOOL-aLoweredFloor-12 TOOL-aLoweredFloor-8 TOOL-aLoweredFloor-9.

Ids whose spec moved past its audited revision: none — 0 of 9 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aLoweredFloor-3` | no |
| 2 | `TOOL-aLoweredFloor-4` | no |
| 3 | `TOOL-aLoweredFloor-5` | no |
| 4 | `TOOL-aLoweredFloor-6` | no |
| 5 | `TOOL-aLoweredFloor-7` | no |
| 6 | `TOOL-aLoweredFloor-8` | no |
| 7 | `TOOL-aLoweredFloor-9` | no |
| 8 | `TOOL-aLoweredFloor-10` | no |
| 9 | `TOOL-aLoweredFloor-12` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-04-prompt-TOOL-aLoweredFloor-6-fix-3.md`, `2026-12-04-prompt-TOOL-aLoweredFloor-6-fix-2.md` and 10 more under prompts/ |
| reviews | `2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md` (CLEAN WITH FIXES) |
| red-fix | `2026-12-03-build-TOOL-aLoweredFloor-7-red-fix-4.md`, `2026-12-03-build-TOOL-aLoweredFloor-6-red-fix-5.md` and 4 more under build/ |
| widen | `2026-12-03-build-TOOL-aLoweredFloor-5-widen-1.md`, `2026-12-03-build-TOOL-aLoweredFloor-12-widen-4.md` and 2 more under build/ |
| research | `2026-12-02-build-TOOL-aLoweredFloor-5-1-probe.md`, `2026-12-02-build-TOOL-aLoweredFloor-4-1-probe.md` |
| logs | `2026-12-03-build-TOOL-aLoweredFloor-9-1-acceptance-ledger.md`, `2026-12-03-build-TOOL-aLoweredFloor-8-1-acceptance-ledger.md` and 10 more under build/ |
| open asks | `BACKLOG.md`, 1 open |
| card ref | `refs/gov/builds/aLoweredFloor/card` |
<!-- /gen:build-routes -->
