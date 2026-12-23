---
slug: dUncutBrief
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-23
ids: TOOL-dUncutBrief-1 TOOL-dUncutBrief-2 TOOL-dUncutBrief-3
authorized-by: slug
caused-by: 2f4a4da0-1fe2-4c96-a48a-807e3825200d
---

# dUncutBrief — a brief's limitations and a framing's stop list reach the role whole

## The problem this build exists to solve
The kickoff's brief skeleton writes a `### Limitations` section, and no role's `reads` names it, so
`handoff.py render` hands a role every other sub-head and drops that one without a word. In build
dSteadyHold the owner's limits had to be repeated elsewhere. In the same build a prompt writer's stop
list reached the spec writer as its opening words alone, `Stop once all of these hold:`: the reader of a
return written as `key: value` lines keeps one line per field and drops the rest. The task and the
brief are recorded under `prompts/`.

## Expected improvements
- Each role that reads a brief is handed its limitations verbatim, or told on the `Not supplied` line that the brief has none.
- A multi-line field of a `key: value` return is read whole.

## Detriments if this is not built
- A limit the owner set binds nobody the build spawns, and nothing says it was dropped.
- A role is handed a stop condition that names no condition.

## Build-level rules
- This README carries no grant key, so it grants nothing that a spec does not; merge and push wait for the owner's explicit ask.
- The roles adopter self-test is a held suite: it runs only on the owner's typed `slow suites:`, else named owed.
- No spec audit is declared.
- M2 at de682d1f: units 1 and 2 MISSING. Both edit `tools/roles/roles_lib.py` and `tools/roles/README.md`, so they run in order.
- Unit 3 is the closing review's: round 1 converged with no BLOCKER and no HIGH, and its two MEDIUM items and one LOW are that one unit.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dUncutBrief-1` | `brief:limitations` joins the closed `reads` vocabulary, and every role that reads a brief reads it as optional |
| 2 | `TOOL-dUncutBrief-2` | the `key: value` return reader keeps a text field's continuation lines, so a framing's stop list renders whole |
| 3 | `TOOL-dUncutBrief-3` | committed plants hold the return reader's `answers` and refusal reads, and a refusal's message stops its remedy at the arm's own fields |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node d · opened 2026-12-23 · streams tooling
ids TOOL-dUncutBrief-1 TOOL-dUncutBrief-2 TOOL-dUncutBrief-3

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dUncutBrief-1 — a brief's limitations join the `reads` vocabulary, and each role that reads a brief is handed them](spec/2026-12-23-spec-TOOL-dUncutBrief-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-24 |
| [TOOL-dUncutBrief-2 — a `text` field of a `key: value` return is read with every line it was written with](spec/2026-12-23-spec-TOOL-dUncutBrief-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-24 |
| [TOOL-dUncutBrief-3 — committed plants hold the return reader's `answers` and refusal reads, and a refusal prints its remedy alone](spec/2026-12-24-spec-TOOL-dUncutBrief-3.md) | 3 | 2 | CLOSED | rev-1 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 21 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dUncutBrief-1 TOOL-dUncutBrief-2 TOOL-dUncutBrief-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dUncutBrief-1` | no |
| 2 | `TOOL-dUncutBrief-2` | no |
| 3 | `TOOL-dUncutBrief-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-dUncutBrief-3-brief.md`, `2026-12-24-prompt-TOOL-dUncutBrief-2-fold.md` and 10 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-dUncutBrief-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-24-build-TOOL-dUncutBrief-2-deviation-2.md`, `2026-12-24-build-TOOL-dUncutBrief-1-deviation-1.md` |
| widen | `2026-12-24-build-TOOL-dUncutBrief-1-widen-1.md` |
| logs | `2026-12-24-build-TOOL-dUncutBrief-3-1-acceptance-ledger.md`, `2026-12-24-build-TOOL-dUncutBrief-2-1-acceptance-ledger.md` and 3 more under build/ |
| card ref | `refs/gov/builds/dUncutBrief/card` |
<!-- /gen:build-routes -->
