---
slug: dSummedRow
opened: 2026-12-22
ids: TOOL-dSummedRow-1 TOOL-dSummedRow-2
authorized-by: prompt
status: OPEN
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
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-22 · streams tooling
ids TOOL-dSummedRow-1 TOOL-dSummedRow-2

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 5 bound to this build, across 2 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: none — every unit id has one.

Ids whose spec moved past its audited revision: none — 0 of 0 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

*No spec under this build declares an `order` verb; the build order is whatever its authored plan states.*
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| run state | `RUN.md` |
| briefs | `2026-12-22-prompt-TOOL-dSummedRow-1-spec-brief.md`, `2026-12-22-prompt-TOOL-dSummedRow-1-brief.md` and 2 more under prompts/ |
| disposition | `2026-12-22-build-TOOL-dSummedRow-1-disposition-1.md` |
| card ref | `refs/gov/builds/dSummedRow/card` |
<!-- /gen:build-routes -->
