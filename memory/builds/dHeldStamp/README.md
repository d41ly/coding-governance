---
slug: dHeldStamp
opened: 2026-12-22
ids: TOOL-dHeldStamp-1 TOOL-dHeldStamp-2 TOOL-dHeldStamp-3 TOOL-dHeldStamp-4
authorized-by: prompt
---

# dHeldStamp — a re-render keeps the base's stamp on a row a merge dropped

## The problem this build exists to solve
Three builds in a row (dGradedGrowth, dLeanLanding, dSettledFork) lost a full bar of about 40 minutes to `ratchet (seed laundering)`: a merge of main, or `push-main.sh --prepare`, re-dated rows of `memory/project/code-purpose-pending.txt` whose functions never changed. The file is `merge=ours`, so a merge can drop rows the other side holds, and the landing's re-render writes each dropped row back through `tools/playbook/positional.py#write_list`, which stamps HEAD's sha on any key the working file lacks. The prompt is the record under `prompts/`.

## Expected improvements
- A merge or prepare that touches no function leaves that function's row date unchanged.
- No more hand repairs of re-dated rows after a red bar.

## Detriments if this is not built
- Every landing that merges main over a changed pending list risks a red full bar and a hand repair.
- Hand repairs of a ratchet population are exactly what the ratchet exists to make suspicious.

## Build-level rules
- Out of scope: the seed-laundering check's own logic, and any other registry semantics.
- One unit, one mechanism: the list writer's stamp rule, with its RED-then-GREEN test.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dHeldStamp-1` | `write_list` gives a key its working file lacks the count, sha and disposition the compare base holds for it, and stamps HEAD's sha only on a key the base lacks |
| 2 | `TOOL-dHeldStamp-2` | the closing review's MEDIUM and two LOWs: the `held` plant tells the base's carry from the fallback by count and disposition and stages the unparsable-base fallback, and the README names the in-progress-merge limit |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 2 unit(s) · node d · opened 2026-12-22 · streams tooling
ids TOOL-dHeldStamp-1 TOOL-dHeldStamp-2 TOOL-dHeldStamp-3 TOOL-dHeldStamp-4

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dHeldStamp-1 — a re-render keeps the base's stamp on a row a merge dropped](spec/2026-12-22-spec-TOOL-dHeldStamp-1.md) | 1 | 2 | CLOSED | rev-1 | 2026-12-22 |
| [TOOL-dHeldStamp-2 — the held plant tells the base's carry from the fallback, and the README states the merge limit](spec/2026-12-22-spec-TOOL-dHeldStamp-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-22 |
<!-- /gen:build-units -->

Records: 26 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dHeldStamp-1 TOOL-dHeldStamp-2.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dHeldStamp-1` | no |
| 2 | `TOOL-dHeldStamp-2` | no |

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
| briefs | `2026-12-22-prompt-TOOL-dHeldStamp-2-spec-brief.md`, `2026-12-22-prompt-TOOL-dHeldStamp-2-fold.md` and 9 more under prompts/ |
| reviews | `2026-12-22-review-TOOL-dHeldStamp-1-closing-diff-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-22-build-TOOL-dHeldStamp-2-deviation-1.md` |
| red-fix | `2026-12-22-build-TOOL-dHeldStamp-1-red-fix-1.md` |
| disposition | `2026-12-22-build-TOOL-dHeldStamp-1-disposition-1.md` |
| leg-tail | `2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-4.md`, `2026-12-22-build-TOOL-dHeldStamp-1-leg-tail-3.md` and 2 more under build/ |
| flake | `2026-12-22-build-TOOL-dHeldStamp-1-flake-3.md`, `2026-12-22-build-TOOL-dHeldStamp-1-flake-2.md` and 1 more under build/ |
| research | `2026-12-22-build-TOOL-dHeldStamp-1-reuse-scout.md` |
| logs | `2026-12-22-build-TOOL-dHeldStamp-2-1-acceptance-ledger.md`, `2026-12-22-build-TOOL-dHeldStamp-1-runlog-b126ebce.md` and 1 more under build/ |
| open asks | `BACKLOG.md`, 0 open |
| card ref | `refs/gov/builds/dHeldStamp/card` |
<!-- /gen:build-routes -->
