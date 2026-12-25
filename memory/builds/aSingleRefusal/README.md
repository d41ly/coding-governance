---
slug: aSingleRefusal
opened: 2026-12-23
ids: TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-6 TOOL-aSingleRefusal-7
---

# aSingleRefusal — a commit is refused once, and the red-fix limits come before the push

## The problem this build exists to solve

The review aCountedHours counted 582 failed commit attempts in two large builds, 12.2 hours in all. Each
attempt ran the whole hook and showed one reason. It also found a build that waited 13.7 hours for an
override, because the push graded its own pushed fixes by a rule the close had not shown it.

## Expected improvements

- A refused commit ends with one list of every fault its checks found.
- A stale codebase map or build index is rendered into the commit, also when the commit names paths.
- A red-fix commit over a limit never reaches the remote, and a green close means what the push means.

## Detriments if this is not built

- Every large build pays for the same repeated hook runs and can meet the same late refusal at its push.

## Build-level rules

- The units are built one after the other, in number order. TOOL-aSingleRefusal-3 and TOOL-aSingleRefusal-4 are what the
  closing review of the first two promoted, and TOOL-aSingleRefusal-5 is what its second round promoted. The owner asked for TOOL-aSingleRefusal-7 on
  2026-12-25, after the first five were on the remote.
- The owner declared no spec audit. Round 1 of the closing diff review covers the first two units, round 2 the next
  two, round 3 the fifth, and round 4 the last.
- The build is attended. It does not merge and does not push: the owner decides the landing.
- No change here may weaken what a hook refuses.

## Parked decisions

none

<!-- roster:units -->
| Unit | Tier | Mechanism |
|---|---|---|
| `TOOL-aSingleRefusal-1` | 2 | `.githooks/pre-commit` ends a refusal with one list of every fault, and renders the map and the index into the commit whatever its form; closes TOOL-aCountedHours-5 |
| `TOOL-aSingleRefusal-2` | 2 | the red-fix limits are graded at the commit and at every push, and the close's bar receives the push base; closes TOOL-aCountedHours-11 |
| `TOOL-aSingleRefusal-3` | 2 | the index generator and its readers list the index git handed the hook, so a commit's rendered index names only what the commit holds; answers H1 of the closing review |
| `TOOL-aSingleRefusal-4` | 2 | a crashed limits check no longer reads as a breach, and the arms and texts of the closing review's other ten findings; answers M1 to M5 and L1 to L5 |
| `TOOL-aSingleRefusal-5` | 2 | a render never writes into a foreign index, and a limits check that crashes refuses the push instead of admitting it; answers H1 and H2 of the closing review's second round |
| `TOOL-aSingleRefusal-7` | 1 | `tools/check-wiring.sh` moves each refreshed hook whole over the shared copy, so a push or a commit that is running ends with the hook it began with |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 6 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-6 TOOL-aSingleRefusal-7

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aSingleRefusal-1 — a commit is refused once, with every fault in one last list, and its map and index are rendered into it](spec/2026-12-23-spec-TOOL-aSingleRefusal-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aSingleRefusal-2 — the red-fix limits are graded at the commit and at every push, and the close's bar is given the push base](spec/2026-12-23-spec-TOOL-aSingleRefusal-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aSingleRefusal-3 — the build index is graded and rendered from the index git hands the hook](spec/2026-12-24-spec-TOOL-aSingleRefusal-3.md) | 3 | 2 | CLOSED | rev-2 | 2026-12-24 |
| [TOOL-aSingleRefusal-4 — a crashed limits check is not read as a breach, and each rule of the two hooks has an arm that can fail](spec/2026-12-24-spec-TOOL-aSingleRefusal-4.md) | 4 | 2 | CLOSED | rev-3 | 2026-12-24 |
| [TOOL-aSingleRefusal-5 — a render never writes into a foreign index, and a limits check that crashes refuses the push](spec/2026-12-24-spec-TOOL-aSingleRefusal-5.md) | 5 | 2 | CLOSED | rev-2 | 2026-12-24 |
| [TOOL-aSingleRefusal-7 — the refresh of the shared hooks never changes a hook that is running](spec/2026-12-25-spec-TOOL-aSingleRefusal-7.md) | 6 | 1 | INPROGRESS | rev-1 | 2026-12-25 |
<!-- /gen:build-units -->

Records: 38 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2 TOOL-aSingleRefusal-3 TOOL-aSingleRefusal-4 TOOL-aSingleRefusal-5 TOOL-aSingleRefusal-7.

Ids whose spec moved past its audited revision: none — 0 of 6 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aSingleRefusal-1` | no |
| 2 | `TOOL-aSingleRefusal-2` | no |
| 3 | `TOOL-aSingleRefusal-3` | no |
| 4 | `TOOL-aSingleRefusal-4` | no |
| 5 | `TOOL-aSingleRefusal-5` | no |
| 6 | `TOOL-aSingleRefusal-7` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-aSingleRefusal-5-2-builder.md`, `2026-12-24-prompt-TOOL-aSingleRefusal-5-1-prompt-writer.md` and 13 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aSingleRefusal-5-closing-diff-round3.md` (CLEAN WITH FIXES), `2026-12-24-review-TOOL-aSingleRefusal-3-closing-diff-round2.md` (CLEAN WITH FIXES) and 1 more under reviews/ |
| deviation | `2026-12-25-build-TOOL-aSingleRefusal-7-deviation-3.md`, `2026-12-24-build-TOOL-aSingleRefusal-5-deviation-2.md` and 7 more under build/ |
| widen | `2026-12-25-build-TOOL-aSingleRefusal-7-widen-7.md`, `2026-12-25-build-TOOL-aSingleRefusal-7-widen-6.md` and 5 more under build/ |
| research | `2026-12-23-build-TOOL-aSingleRefusal-1-research-concept-tests.md`, `2026-12-23-build-TOOL-aSingleRefusal-1-concept-tests-instruments.md` |
| logs | `2026-12-24-build-TOOL-aSingleRefusal-1-agent-ledger.md`, `2026-12-24-build-TOOL-aSingleRefusal-1-1-acceptance-ledger.md` |
| open asks | `BACKLOG.md`, 1 open |
| card ref | `refs/gov/builds/aSingleRefusal/card` |
<!-- /gen:build-routes -->
