---
slug: aDeferredReader
opened: 2026-11-28
ids: TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 TOOL-aDeferredReader-3
---

# aDeferredReader — reader coverage reds no key whose reader is specced and deferred

## The problem this build exists to solve

The `policy check` leg is red on `origin/main` at `9dcc07a99`, and the red blocks every landing over it. Its arm
`arm_reader_coverage` finds no reader for `help.atlas`, `memory.map-budget` and `memory.map-overflow`, three keys
owned by dTotalRecall. Their readers, `gen_atlas.py` and `gov_map.py`, are specced in TOOL-dTotalRecall-26, -14 and
-15, and all three units are DEFERRED, so no code reads the keys. The arm grades a key once its owner build has
landed, and dTotalRecall landed at `a9dcf9393` with those three units carried forward.

By `03ef4e6c0`, dBoundRoles' landing added four more reds: `prompts.author`, `roles.effort.<role>`,
`roles.effort.<workflow>.<stage>` and `roles.effort.default`. Their readers exist, but each passes its key through a
name the scan does not follow. TOOL-aDeferredReader-3 extends the scan, on the owner's "Extend this build".

## Expected improvements

- A landed owner's key carried only by DEFERRED specs prints one disposition line naming them, never a finding.
- The finding comes back the moment any carrying spec leaves DEFERRED without its reader built.

## Detriments if this is not built

- Every landing on main waits on a red that no unit of the owning build can clear until it is built.

## Build-level rules

- **Classification (M2)**: one unit, MISSING at open, Tier-2 (a gate's disposition changes).
- `tools/loop/position.py` and `tools/memory-tree/routed_commits.py` are not edited; other sessions are landing them.
- The catalogue, `presets.toml` and `unsummarised-keys.txt` are not edited, and how landed owners are derived is not changed.
- No merge and no push without the owner's explicit ask in the building session.

## Parked decisions

None.

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aDeferredReader-1` | reader coverage disposes a graded key with no reader whose every carrying spec is DEFERRED |
| 2 | `TOOL-aDeferredReader-2` | the closing review's three mediums and one low, batched (M4): the carried-repo fixture restores the module state it evicts, AC1 compares what the unit moves, the carrier rules and the multi-carrier line each get a sub-case that fails |
| 3 | `TOOL-aDeferredReader-3` | reader coverage follows a key passed by a JS module constant, a Python name bound to a literal or a joined literal, or a `for` over a tuple of literals, so the four dBoundRoles keys `origin/main` reds at `03ef4e6c0` read as read |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 3 unit(s) · node a · opened 2026-11-28 · streams tooling
ids TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 TOOL-aDeferredReader-3

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aDeferredReader-1 — reader coverage disposes a graded key with no reader whose every carrying spec is DEFERRED](spec/2026-11-28-spec-TOOL-aDeferredReader-1.md) | 1 | 2 | INPROGRESS | rev-9 | 2026-11-30 |
| [TOOL-aDeferredReader-2 — the closing review's three mediums and one low, batched: the fixture puts back the import state it moves, AC1 is re-observed on one HEAD, and each carrier rule gets a sub-case that fails](spec/2026-11-28-spec-TOOL-aDeferredReader-2.md) | 2 | 1 | CLOSED | rev-3 | 2026-11-29 |
| [TOOL-aDeferredReader-3 — reader coverage follows a key passed by a JS module constant, a Python name bound to a literal or a joined literal, or a `for` over a tuple of literals](spec/2026-11-29-spec-TOOL-aDeferredReader-3.md) | 3 | 2 | CLOSED | rev-2 | 2026-11-30 |
<!-- /gen:build-units -->

Records: 52 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 TOOL-aDeferredReader-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aDeferredReader-1` | no |
| 2 | `TOOL-aDeferredReader-2` | no |
| 3 | `TOOL-aDeferredReader-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-11-30-prompt-TOOL-aDeferredReader-3-revision.md`, `2026-11-30-prompt-TOOL-aDeferredReader-3-2-spec-writer.md` and 38 more under prompts/ |
| reviews | `2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3.md` (CLEAN WITH FIXES), `2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round5.md` (CLEAN WITH FIXES) and 3 more under reviews/ |
| logs | `2026-11-30-build-TOOL-aDeferredReader-3-2-acceptance-ledger.md`, `2026-11-30-build-TOOL-aDeferredReader-1-3-acceptance-ledger.md` and 5 more under build/ |
| card ref | `refs/gov/builds/aDeferredReader/card` |
<!-- /gen:build-routes -->
