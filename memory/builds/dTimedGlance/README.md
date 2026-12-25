---
slug: dTimedGlance
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-24
ids: TOOL-dTimedGlance-1 TOOL-dTimedGlance-2 TOOL-dTimedGlance-3
authorized-by: slug
asks: TOOL-dLinkedLibrary-133
caused-by: fd3aa413-1249-4828-9aa9-a640ae3b569f
---

# dTimedGlance — the runner's other process-table reads get the census's bound, and an unanswered one reads unknown

## The problem this build exists to solve
Units 10 and 12 of dSteadyBar bounded the census read in `measure_foreign`, and `tools/run-gates/run-gates.sh` still starts `ps` with no bound in four other places: `remove_descendants`, `scan_group`, `check_residue_gone` and the start-up `ps -W` lookup. A `ps` that never answers, as on node a since 2026-12-15, hangs each of them and so the bar. A bound alone would trade the hang for a wrong answer: today a failed read becomes an empty table, which says nothing is running. The ask is TOOL-dLinkedLibrary-133.

## Expected improvements
- A hung `ps` costs the reap, the retry verdict and the start of a bar one bounded read each, never the bar.
- An unanswered read is reported as unknown, so a reap never claims it cleared a tree it could not see, and a leg never reads HOST beside processes nobody counted.
- One helper owns the bound, so the next `ps` read in the runner has a seam to call.

## Detriments if this is not built
- One wedged process table still stalls every bar on its host, at a breach, at a retry or at start-up.
- The census is safe while the reap beside it is not, and the next reader copies whichever it sees first.

## Build-level rules
- Two units, both Tier 2 (a shipped kit edit): the bounded read, and unit 3, which the closing review's exit promoted from its one medium and four lows (M4).
- Built on dSteadyBar's prepared landing `3ee136935d`, not on main (owner, 2026-12-24). It cannot land before that build does.
- No spec audit is declared: one unit, and the owner's go named none.
- M2: unit 1 MISSING at `3ee136935d`, unit 3 MISSING at `a8e0631ed4`.
- The build edits `tools/run-gates/run-gates.sh`, so its red attribution reads every red OWN; the landing is the owner's (manifest correction 2026-11-08).
- No slow suite runs without the owner's typed `slow suites:`; an arm is verified by a hermetic probe built from its suite's own setup, and the suite run is warned owed.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dTimedGlance-1` | one bounded process-table read that five callers share, and an unanswered read that each reports as unknown (closes TOOL-dLinkedLibrary-133) |
| 3 | `TOOL-dTimedGlance-3` | the closing review's medium and lows: the tree kill words its line from the kill's own status, and the arms each half of the change lacks |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 2 unit(s) · node d · opened 2026-12-24 · streams tooling
ids TOOL-dTimedGlance-1 TOOL-dTimedGlance-2 TOOL-dTimedGlance-3

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dTimedGlance-1 — every ps read of the bar runner goes through one bounded read, and an unanswered one is reported as unknown](spec/2026-12-24-spec-TOOL-dTimedGlance-1.md) | 1 | 2 | INPROGRESS | rev-4 | 2026-12-25 |
| [TOOL-dTimedGlance-3 — the tree kill words its line from its own kill, and each half of the bounded read has an arm of its own](spec/2026-12-24-spec-TOOL-dTimedGlance-3.md) | 2 | 2 | CLOSED | rev-1 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 26 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dTimedGlance-1 TOOL-dTimedGlance-3.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dTimedGlance-1` | no |
| 2 | `TOOL-dTimedGlance-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-25-prompt-TOOL-dTimedGlance-1-restore.md`, `2026-12-25-prompt-TOOL-dTimedGlance-1-fold.md` and 12 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-dTimedGlance-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-25-build-TOOL-dTimedGlance-1-deviation-4.md`, `2026-12-24-build-TOOL-dTimedGlance-1-deviation-3.md` and 2 more under build/ |
| red-fix | `2026-12-25-build-TOOL-dTimedGlance-3-red-fix-1.md` |
| widen | `2026-12-25-build-TOOL-dTimedGlance-1-widen-3.md`, `2026-12-24-build-TOOL-dTimedGlance-3-widen-2.md` and 1 more under build/ |
| logs | `2026-12-24-build-TOOL-dTimedGlance-3-acceptance-ledger.md`, `2026-12-24-build-TOOL-dTimedGlance-1-agent-ledger.md` and 1 more under build/ |
| open asks | `BACKLOG.md`, 1 open |
| card ref | `refs/gov/builds/dTimedGlance/card` |
<!-- /gen:build-routes -->
