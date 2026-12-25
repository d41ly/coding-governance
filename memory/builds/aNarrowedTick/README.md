---
slug: aNarrowedTick
opened: 2026-12-23
ids: TOOL-aNarrowedTick-1 TOOL-aNarrowedTick-2 TOOL-aNarrowedTick-3 TOOL-aNarrowedTick-4 TOOL-aNarrowedTick-5 TOOL-aNarrowedTick-6 TOOL-aNarrowedTick-7
---

# aNarrowedTick — starting one build serves that build alone, and a run stopped by its login tells the owner

## The problem this build exists to solve

`run.py <slug>` starts one build by running the whole node tick. The tick walks every worktree and starts
a supervisor for every live build lease of the node, another session's build among them. And a run whose
session stops on an expired login or a usage limit tells nobody: the tick skips it in a log line, and an
owner once found out hours later. Both asks come from the build aCountedHours, which measured them.

## Expected improvements

- `run.py <slug>` starts the named build's supervisor and no other, and answers in under a minute.
- The scheduled node tick still serves every lease and every other step it served before.
- A run whose last event is a login or usage-limit error raises one owner item within one tick.

## Detriments if this is not built

- Starting a build can start a second driver over a build another session is building.
- A run stopped by its login waits until somebody looks.

## Build-level rules

- The build is attended. It authorizes no unattended run, no merge and no push.
- The owner chose on 2026-12-22 to go straight to code for this family of fixes, so no spec audit is declared.
- Unit 1 is built and committed before unit 2 starts, since both change `tools/runtime/resume-tick.sh`.
- Files this build may edit: under `tools/runtime/`, and `help/runtime.md`. A change elsewhere is a companion the bar asks for.
- Every test runs over a scratch repository or a dry run. No real build, lease or session is started, stopped, resumed or messaged.
- The held self-test suites do not run here: each new arm is observed RED and GREEN by a direct check.
- Classification at BASE (M2): both units MISSING, specced from the brief under `prompts/`.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aNarrowedTick-1` | the node tick takes a build to serve, and `run.py` passes the one it was given |
| 2 | `TOOL-aNarrowedTick-2` | the node tick raises an owner item for a run whose last event is a login or usage-limit error |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 2 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aNarrowedTick-1 TOOL-aNarrowedTick-2 TOOL-aNarrowedTick-3 TOOL-aNarrowedTick-4 TOOL-aNarrowedTick-5 TOOL-aNarrowedTick-6 TOOL-aNarrowedTick-7

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aNarrowedTick-1 — the node tick takes a build to serve, and `run.py` passes the one it was given](spec/2026-12-23-spec-TOOL-aNarrowedTick-1.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-23 |
| [TOOL-aNarrowedTick-2 — the node tick reports a run stopped by a login or usage-limit error as one owner item](spec/2026-12-23-spec-TOOL-aNarrowedTick-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-23 |
<!-- /gen:build-units -->

Records: 41 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aNarrowedTick-1 TOOL-aNarrowedTick-2.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aNarrowedTick-1` | no |
| 2 | `TOOL-aNarrowedTick-2` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-23-prompt-TOOL-aNarrowedTick-2-fold.md`, `2026-12-23-prompt-TOOL-aNarrowedTick-2-9-prompt-writer.md` and 21 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aNarrowedTick-1-closing-diff-round2.md` (CLEAN WITH FIXES), `2026-12-23-review-TOOL-aNarrowedTick-1-closing-diff-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-23-build-TOOL-aNarrowedTick-2-deviation-5.md`, `2026-12-23-build-TOOL-aNarrowedTick-2-deviation-4.md` and 5 more under build/ |
| red-fix | `2026-12-24-build-TOOL-aNarrowedTick-2-red-fix-1.md` |
| widen | `2026-12-23-build-TOOL-aNarrowedTick-2-widen-2.md`, `2026-12-23-build-TOOL-aNarrowedTick-2-widen-1.md` and 2 more under build/ |
| research | `2026-12-23-build-TOOL-aNarrowedTick-2-research-login-stop.md` |
| logs | `2026-12-23-build-TOOL-aNarrowedTick-2-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-aNarrowedTick-1-agent-ledger.md` and 1 more under build/ |
| open asks | `BACKLOG.md`, 4 open |
| card ref | `refs/gov/builds/aNarrowedTick/card` |
<!-- /gen:build-routes -->
