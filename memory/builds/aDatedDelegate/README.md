---
slug: aDatedDelegate
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-24
ids: TOOL-aDatedDelegate-1 TOOL-aDatedDelegate-2 TOOL-aDatedDelegate-3 TOOL-aDatedDelegate-4
asks: TOOL-aBatchedPacket-3
caused-by: e70ce167-eef3-40b7-bf6c-4d6b0d9cdfd7
---

# aDatedDelegate — the lander mints the version the verdict-epoch gate asks for

## The problem this build exists to solve

`check-verdict-epoch.sh` counts `tools/check-spec-tokens.py` among the files that move the memory-tree engine's verdicts,
so a change to it owes a new `KIT_MEMORY_TREE_VERSION`. Versions are minted by the lander, through `govkit.py mint`, which
reads each kit's shipped files alone. No kit ships that checker, so the minter never owes the version, the gate reds at the
push, and only a hand can clear it. That happened in `TOOL-aBatchedPacket-3` and again on 2026-12-24.

## Expected improvements

- A landing that moves a delegate no kit ships gets its version from the lander, and the push bar's gate finds it dated.
- The two readers take the delegate list from one line, so a delegate added later reaches both.

## Detriments if this is not built

- Each such landing spends a whole bar on a red that only a hand bump clears.

## Build-level rules

- The build is attended. It authorizes no unattended run, no merge and no push; the owner decides the landing.
- Its base is local `main` at `00ac1f245f`, which carries the hand bump this build makes unnecessary.
- The gate is not weakened and no delegate is dropped. `tools/push-main.sh` is not edited, since another branch holds it.
- The held self-test suites do not run here: the new arm is observed RED and GREEN by calling its one function.
- No spec audit is declared: one unit, and no open fork.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node a · opened 2026-12-24 · streams tooling
ids TOOL-aDatedDelegate-1 TOOL-aDatedDelegate-2 TOOL-aDatedDelegate-3 TOOL-aDatedDelegate-4

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aDatedDelegate-1 — the minter owes a version for the delegates the verdict-epoch gate scans](spec/2026-12-24-spec-TOOL-aDatedDelegate-1.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-25 |
<!-- /gen:build-units -->

Records: 24 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aDatedDelegate-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aDatedDelegate-1` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-25-prompt-TOOL-aDatedDelegate-1-merge-fix-brief.md`, `2026-12-25-prompt-TOOL-aDatedDelegate-1-fold.md` and 15 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aDatedDelegate-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-25-build-TOOL-aDatedDelegate-1-deviation-3.md`, `2026-12-24-build-TOOL-aDatedDelegate-1-deviation-2.md` and 1 more under build/ |
| logs | `2026-12-25-build-TOOL-aDatedDelegate-1-role-metrics.tsv`, `2026-12-24-build-TOOL-aDatedDelegate-1-agent-ledger.md` and 1 more under build/ |
| open asks | `BACKLOG.md`, 2 open |
| card ref | `refs/gov/builds/aDatedDelegate/card` |
<!-- /gen:build-routes -->
