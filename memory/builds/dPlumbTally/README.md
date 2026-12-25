---
slug: dPlumbTally
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-24
ids: TOOL-dPlumbTally-1 TOOL-dPlumbTally-2
authorized-by: slug
caused-by: ac77ec71-5810-4c41-a015-fd2eacb2d509
---

# dPlumbTally — the pass scan counts what the bar counts, and an attribution sees a moved file's old path

## The problem this build exists to solve
Two readers in the run-gates kit answer from less than they need. `pass_shell.py` hands the spawn-idiom
scan only the shell files a pass touched, so the scan loads no library they source, and a `$(f …)` whose
`f` lives in one is not counted: over `e0f261ed..1142b3cb` it tells the reader to lower `run-gates.sh`
from 8 to 7 and `unattended.sh` from 42 to 41, and to delete `check-unattended.sh`'s row, while the bar's
own run of the same row accepts all three. dMendedMail lowered a right row on that word and restored it.
And the red attribution in `run-gates.sh` reads its changed paths with rename detection on, so a file
moved out of a checker's directory shows only its new path, and a red the move caused is not read OWN.

## Expected improvements
- A pass's spawn-idiom finding names the figure the bar will measure, so its remedy is safe to follow.
- A moved file's old path is among the attribution's changed paths, as the runner's other two diffs have it.

## Detriments if this is not built
- A right registry row keeps being lowered at a pass and red at the bar.
- A branch that moves a checker's helper can have the red it caused read as inherited.

## Build-level rules
- Two units, both Tier 2 (shipped kit edits), built in order: they share the kit's version, its README and its suite.
- Classification at opening (M2): both MISSING.
- No spec audit is declared: the task that asked for the build names none.
- The build edits `tools/run-gates/run-gates.sh`, so its red attribution reads every red OWN (manifest correction 2026-11-08); a red leg is re-run on an `origin/main` worktree to tell whose it is.
- No slow suite runs without the owner's typed `slow suites:`; each new arm is observed red and green alone, and the suite is reported owed.
- dSteadyBar edits `run-gates.sh` and its suite in other places at the same time; whichever lands second reconciles the version and the generated records.

## Parked decisions
- Merging to main and pushing each wait for the owner's explicit ask. RESOLVED (owner, 2026-12-25): the owner asked for every finished branch to land in one push.
- Unit 1 did not land: TOOL-aLeashedReaper-2 reached main first with the same count, so only unit 2's change went in.

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dPlumbTally-1` | the pass-time spawn-idiom scan measures a touched file as the bar's own run of that row does, sourced libraries included |
| 2 | `TOOL-dPlumbTally-2` | the red attribution's changed paths name both sides of a rename |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 2 unit(s) · node d · opened 2026-12-24 · streams tooling
ids TOOL-dPlumbTally-1 TOOL-dPlumbTally-2

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dPlumbTally-1 — the pass-time spawn-idiom scan measures a touched file as the bar's own run of that row does](spec/2026-12-24-spec-TOOL-dPlumbTally-1.md) | 1 | 2 | WONTDO | rev-2 | 2026-12-25 |
| [TOOL-dPlumbTally-2 — the red attribution's changed paths name both sides of a rename](spec/2026-12-24-spec-TOOL-dPlumbTally-2.md) | 2 | 2 | CLOSED | rev-1 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 5 bound to this build, across 3 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dPlumbTally-1 TOOL-dPlumbTally-2.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dPlumbTally-1` | no |
| 2 | `TOOL-dPlumbTally-2` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-dPlumbTally-1-brief.md` |
| widen | `2026-12-24-build-TOOL-dPlumbTally-2-widen-2.md`, `2026-12-24-build-TOOL-dPlumbTally-1-widen-1.md` |
| logs | `2026-12-24-build-TOOL-dPlumbTally-2-acceptance-ledger.md`, `2026-12-24-build-TOOL-dPlumbTally-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/dPlumbTally/card` |
<!-- /gen:build-routes -->
