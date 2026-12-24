---
slug: dSummedRow
opened: 2026-12-22
ids: TOOL-dSummedRow-1 TOOL-dSummedRow-2 TOOL-dSummedRow-3 TOOL-dSummedRow-4 TOOL-dSummedRow-5
authorized-by: prompt
---

# dSummedRow — a ledger row both sides changed merges by its direction's declared rule, or conflicts

## The problem this build exists to solve

The row-merge driver keys a baseline ledger's rows and, for a row both sides changed, keeps the side
with the lower count. On 2026-12-21 dLightToll's landing merged a `shell-role` row that main had raised
to 18422 and the branch to 17914, from 17889: the driver kept 17914, reported no row conflict, and the
bar caught the loss only because the true count, 18447, sat above it. A shrink-only count is a
population size, so two concurrent changes add; picking one side is wrong whichever it picks. The
owner's prompt and the evidence are recorded under `prompts/`.

## Expected improvements

- A ledger row both sides changed resolves by the rule its direction declares, and the audit line names it.
- A row no declared rule can settle is a row conflict, and the merge fails.
- A ledger direction or a `merge=rows` registry with no reconcile rule reds a gate leg.

## Detriments if this is not built

- Every landing where two branches widened one hot shell file loses a widen and owes a red-fix.
- A kept count too high passes silently under the `ceiling` direction.

## Build-level rules

- **Classification (M2)**: two units, MISSING at open, specced by the spec-writer role.
- Both units edit the shipped memory-tree kit, so both are Tier-2.
- No spec audit: the prompt asks for none, and a run may not opt itself in.
- No write to `memory/project/code-purpose-pending.txt` or `tools/push-main.sh`: a sibling build owns them.

## Parked decisions

- none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dSummedRow-1` | the ledger reconcile rule: a row both sides changed resolves by its direction's declared rule (sum, lower or conflict), counted on the audit line |
| 2 | `TOOL-dSummedRow-2` | the `--check` leg grades every `merge=rows` path's reconcile rule and the rule table against the factory's directions, both ways |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 2 unit(s) · node d · opened 2026-12-22 · streams tooling
ids TOOL-dSummedRow-1 TOOL-dSummedRow-2 TOOL-dSummedRow-3 TOOL-dSummedRow-4 TOOL-dSummedRow-5

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dSummedRow-1 — a ledger row both sides changed merges by its direction's reconcile rule, or conflicts](spec/2026-12-22-spec-TOOL-dSummedRow-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-dSummedRow-2 — `merge-rows.py --check` grades every `merge=rows` path's reconcile rule, and the rule table against the factory's directions](spec/2026-12-22-spec-TOOL-dSummedRow-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-22 |
<!-- /gen:build-units -->

Records: 35 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dSummedRow-1 TOOL-dSummedRow-2.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dSummedRow-1` | no |
| 2 | `TOOL-dSummedRow-2` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| run state | `RUN.md` |
| the units | the units table above |
| briefs | `2026-12-22-prompt-TOOL-dSummedRow-2-fold.md`, `2026-12-22-prompt-TOOL-dSummedRow-2-build-brief.md` and 12 more under prompts/ |
| reviews | `2026-12-22-review-TOOL-dSummedRow-1-closing-diff-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-22-build-TOOL-dSummedRow-2-deviation-5.md`, `2026-12-22-build-TOOL-dSummedRow-2-deviation-4.md` and 3 more under build/ |
| red-fix | `2026-12-22-build-TOOL-dSummedRow-2-red-fix-1.md` |
| disposition | `2026-12-22-build-TOOL-dSummedRow-1-disposition-1.md` |
| widen | `2026-12-22-build-TOOL-dSummedRow-2-widen-2.md`, `2026-12-22-build-TOOL-dSummedRow-1-widen-1.md` |
| leg-tail | `2026-12-22-build-TOOL-dSummedRow-1-leg-tail-5.md`, `2026-12-22-build-TOOL-dSummedRow-1-leg-tail-4.md` and 3 more under build/ |
| flake | `2026-12-22-build-TOOL-dSummedRow-1-flake-2.md`, `2026-12-22-build-TOOL-dSummedRow-1-flake-1.md` |
| research | `2026-12-22-build-TOOL-dSummedRow-1-reuse-scout.md` |
| logs | `2026-12-22-build-TOOL-dSummedRow-2-1-acceptance-ledger.md`, `2026-12-22-build-TOOL-dSummedRow-1-runlog-a52346be.md` and 1 more under build/ |
| open asks | `BACKLOG.md`, 1 open |
| card ref | `refs/gov/builds/dSummedRow/card` |
<!-- /gen:build-routes -->
