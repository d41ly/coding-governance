---
slug: aLeashedReaper
opened: 2026-12-23
ids: TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-2 TOOL-aLeashedReaper-3
---

# aLeashedReaper — a run ends its own wedged process, and the quick check counts what the bar counts

## The problem this build exists to solve

One wedged process cost a build 10.5 hours: every process listing on the machine hung with it, and no rule let the run
end it. TOOL-aCountedHours-13 holds the owner's ruling of 2026-12-22 on when a run may end a process itself. The quick
check of a unit also counts fewer forks than the merge bar, and its advice then makes the bar fail (TOOL-aCountedHours-40).
And each session's watcher reads every process of the machine by itself, so many sessions together slow the machine until shells miss
their answer limit.

## Expected improvements

- A wedged leftover of a run is ended by that run and logged, and it neither hangs nor reds a bar.
- A pass-leg run that starts no leg within two minutes fails and names what it waits on.
- The quick check and the merge bar report the same fork count for the same file.
- With many sessions open, the watchers of one repository run about one full process scan per tick, not one each.

## Detriments if this is not built

- The next wedged process again stops a build until a person finds it, and the quick check keeps giving advice the bar refuses.

## Build-level rules

- The owner's go is the group order of 2026-12-23, "Start all fixes that can run in parallel, dont wait".
- The kill is built exactly as ruled and nothing wider: all four conditions hold, or the process is left alone.
- The start limit of a pass-leg run is 5 minutes. The ruling of 2026-12-22 said two; the owner answered 5 on 2026-12-23, after 3 of that day's
  8 healthy runs had needed 121 to 162 s to their first leg (PINNED 2026-12-23).
- The third unit was added on 2026-12-23. The owner was asked whether the watchers should share one scan and answered "Yes, build it".
- A kill is tested only on a process the test itself started. No sweep of the machine is run.
- No spec audit is declared: the owner chose to go straight to code for this family of fixes.
- One closing diff review through the role agents, with at most 5 verifiers, then one full bar at the end.
- The owner decided the landing on 2026-12-24: "land it", and "Land as is" for the start limit. One push by another session carries it.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-2 TOOL-aLeashedReaper-3

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aLeashedReaper-1 — a run ends its own wedged leftover and goes on, and a pass-leg run that starts no leg says so](spec/2026-12-23-spec-TOOL-aLeashedReaper-1.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-24 |
| [TOOL-aLeashedReaper-2 — the quick check counts fork sites over the bar's own files](spec/2026-12-23-spec-TOOL-aLeashedReaper-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aLeashedReaper-3 — the session watchers of one repository share one Git Bash scan per tick](spec/2026-12-23-spec-TOOL-aLeashedReaper-3.md) | 3 | 2 | CLOSED | rev-3 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 56 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-2 TOOL-aLeashedReaper-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aLeashedReaper-1` | no |
| 2 | `TOOL-aLeashedReaper-2` | no |
| 3 | `TOOL-aLeashedReaper-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-aLeashedReaper-3-4-builder.md`, `2026-12-24-prompt-TOOL-aLeashedReaper-3-3-prompt-writer.md` and 25 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aLeashedReaper-3-diff-review-round3.md` (CLEAN WITH FIXES), `2026-12-24-review-TOOL-aLeashedReaper-3-diff-review-round2.md` (CLEAN WITH FIXES) and 3 more under reviews/ |
| deviation | `2026-12-24-build-TOOL-aLeashedReaper-3-deviation-9.md`, `2026-12-24-build-TOOL-aLeashedReaper-3-deviation-8.md` and 9 more under build/ |
| widen | `2026-12-24-build-TOOL-aLeashedReaper-1-widen-7.md`, `2026-12-24-build-TOOL-aLeashedReaper-1-widen-6.md` and 5 more under build/ |
| research | `2026-12-23-build-TOOL-aLeashedReaper-3-research-shared-scan.md`, `2026-12-23-build-TOOL-aLeashedReaper-1-research-concept-tests.md` |
| logs | `2026-12-24-build-TOOL-aLeashedReaper-3-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-aLeashedReaper-2-1-acceptance-ledger.md` and 2 more under build/ |
| card ref | `refs/gov/builds/aLeashedReaper/card` |
<!-- /gen:build-routes -->
