---
slug: aKindredCheckout
opened: 2026-12-23
ids: TOOL-aKindredCheckout-1
---

# aKindredCheckout — a hook run from the primary checkout reads a worktree's policy mirror as fresh

## The problem this build exists to solve

A session in a git worktree runs its hooks from the primary checkout, because the desktop app sets
`CLAUDE_PROJECT_DIR` to that checkout. The policy mirror's reader, `tools/policy/policy-mirror.js`, takes the
kit's place as its own directory relative to the repository it reads. Between two checkouts that is a path no
commit holds, so the reader calls a fresh mirror stale and runs the full policy reader twice more. The spawn
guard reads two keys this way, overruns its budget, and the dispatcher refuses the agent start.

## Expected improvements

- A reader in one checkout reads the mirror of any other worktree of the same repository as fresh.
- The spawn guard finishes inside its declared budget for a session in a worktree.

## Detriments if this is not built

- Sessions in a worktree have agent starts, and sometimes plain file reads, refused at random by a timeout.

## Build-level rules

- The build is attended. It authorizes no unattended run, no merge and no push; the owner decides the landing.
- No hook budget rises, no guard refuses less, and a truly stale or absent mirror still reads stale or absent.
- A reader outside the repository it reads keeps the behaviour it has at BASE.
- Files this build may edit: under `tools/policy/`. A change elsewhere is a companion the bar asks for.
- The held self-test suites do not run here: each new arm is observed RED and GREEN by a direct check.
- Classification at BASE (M2): the one unit is MISSING, specced from the brief under `prompts/`.

## Parked decisions

none

<!-- roster:units -->

| Order | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aKindredCheckout-1` | the mirror's reader takes the kit's place from the checkout that holds it, when that checkout and the repository read are worktrees of one repository |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aKindredCheckout-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aKindredCheckout-1 — the policy mirror's reader finds the kit's place across the worktrees of one repository](spec/2026-12-23-spec-TOOL-aKindredCheckout-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 15 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aKindredCheckout-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aKindredCheckout-1` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-aKindredCheckout-1-fold.md`, `2026-12-24-prompt-TOOL-aKindredCheckout-1-4-spec-writer.md` and 9 more under prompts/ |
| reviews | `2026-12-23-review-TOOL-aKindredCheckout-1-closing-diff-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-23-build-TOOL-aKindredCheckout-1-deviation-1.md` |
| logs | `2026-12-23-build-TOOL-aKindredCheckout-1-agent-ledger.md`, `2026-12-23-build-TOOL-aKindredCheckout-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/aKindredCheckout/card` |
<!-- /gen:build-routes -->
