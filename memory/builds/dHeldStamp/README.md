---
slug: dHeldStamp
opened: 2026-12-22
status: OPEN
ids: TOOL-dHeldStamp-1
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
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-22 · streams tooling
ids TOOL-dHeldStamp-1

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 8 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-22-prompt-TOOL-dHeldStamp-1-spec-brief.md`, `2026-12-22-prompt-TOOL-dHeldStamp-1-brief.md` and 4 more under prompts/ |
| disposition | `2026-12-22-build-TOOL-dHeldStamp-1-disposition-1.md` |
| research | `2026-12-22-build-TOOL-dHeldStamp-1-reuse-scout.md` |
| card ref | `refs/gov/builds/dHeldStamp/card` |
<!-- /gen:build-routes -->
