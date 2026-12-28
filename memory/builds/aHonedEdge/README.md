---
slug: aHonedEdge
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-27
ids: TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-5 TOOL-aHonedEdge-6 TOOL-aHonedEdge-7 TOOL-aHonedEdge-8 TOOL-aHonedEdge-9 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-15 TOOL-aHonedEdge-16
authorized-by: prompt
---

# aHonedEdge — one improvement unit per build, proved by a command before anything lands

## The problem this build exists to solve

aKeenWhetstone found that an agent can make the code a build touched cheaper to run, and that two of its five plans
stand: one look at the end of each build, and a look only where a measurement passes its limit. Gov has neither, and
no command that proves an improvement leaves behaviour alone. The owner's prompt is recorded under `prompts/`.

## Expected improvements

- A command that takes one commit and says whether it is a proven improvement, whoever wrote it.
- One improvement unit at the end of a build that asks for it, aimed by measurements and landing with that build.
- Changes to gate files kept in one batch of their own, landing with no owner turn unless a project opts in to one.
- A measured answer to whether the measurements pay for themselves beside the plain closing look.

## Detriments if this is not built

- The two plans stay a comparison on paper, and touched code keeps its needless work.
- Every refactoring rests on green suites, which the evidence shows miss changed behaviour.

## Build-level rules

- The mechanism is an expansion in a kit of its own, `tools/improve/`. No core kit depends on it, and a build that
  does not ask for it closes unchanged.
- It changes no spec, item row or loop definition of a dClosedLoop chain build; what those builds will take over is
  named in an ask.
- The proof is a command's, never the improver's. An improvement never edits the test, fixture, waiver or proof
  that judges it.
- A gate change needs no owner turn by default (owner, 2026-12-27). It owes a stricter proof instead: a planted red
  that the old and the new gate both report, and a commit batch that can be reverted alone.
- `.governance/policy.toml` is the owner's: the keys ship with their readers and defaults, and no run writes a value.
- The losing condition of the trial is committed before its first result.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aHonedEdge-1` | the proof command: one commit graded against its parent, with a stricter proof for a gate file |
| 2 | `TOOL-aHonedEdge-2` | the measurements: a build's touched files read by commands, held to limits and ranked into one pick |
| 3 | `TOOL-aHonedEdge-3` | the improvement unit: the policy keys, the close's step that opens it, the gate batch and the record |
| 4 | `TOOL-aHonedEdge-4` | the trial: the aimed look against the plain closing look on the same builds |
| 5 | `TOOL-aHonedEdge-7` | the grader leaves no folder behind in a copy's git folder, met by the trial |
| 6 | `TOOL-aHonedEdge-10` | the proof sees each file a command leaves and each figure it prints: the closing review's blocker |
| 7 | `TOOL-aHonedEdge-11` | what judges a change is found by a rule: planted reds, judging files, limits and gate modules |
| 8 | `TOOL-aHonedEdge-12` | what lands is what was graded, under the policy that stands when it lands; the driver asks before a review is fired |
| 9 | `TOOL-aHonedEdge-13` | the fix pass over round 2: a moved limit is seen, a weak witness takes no proof away, a drop looks at the branch |
| 10 | `TOOL-aHonedEdge-14` | the proof for a gate file made simple and strict, by the decision that ends the review after round 3 |
| 11 | `TOOL-aHonedEdge-16` | the improvement step picks by the plain order, since the aimed look lost the trial |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 11 unit(s) · node a · opened 2026-12-27 · streams tooling
ids TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-5 TOOL-aHonedEdge-6 TOOL-aHonedEdge-7 TOOL-aHonedEdge-8 TOOL-aHonedEdge-9 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-15 TOOL-aHonedEdge-16

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aHonedEdge-1 — the proof command: one commit graded against its parent](spec/2026-12-27-spec-TOOL-aHonedEdge-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-27 |
| [TOOL-aHonedEdge-2 — the measurements: a build's touched files read by commands and ranked into one pick](spec/2026-12-27-spec-TOOL-aHonedEdge-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-27 |
| [TOOL-aHonedEdge-3 — the improvement unit: one look at the end of a build, and only what is proved lands with it](spec/2026-12-27-spec-TOOL-aHonedEdge-3.md) | 3 | 2 | CLOSED | rev-2 | 2026-12-27 |
| [TOOL-aHonedEdge-4 — the trial: the aimed look against the plain closing look on the same three builds](spec/2026-12-27-spec-TOOL-aHonedEdge-4.md) | 4 | 2 | CLOSED | rev-2 | 2026-12-27 |
| [TOOL-aHonedEdge-7 — the grader leaves no folder behind in a copy's git folder](spec/2026-12-27-spec-TOOL-aHonedEdge-7.md) | 5 | 1 | CLOSED | rev-1 | 2026-12-27 |
| [TOOL-aHonedEdge-10 — the proof sees each file a command leaves, and each figure it prints](spec/2026-12-28-spec-TOOL-aHonedEdge-10.md) | 6 | 2 | CLOSED | rev-2 | 2026-12-28 |
| [TOOL-aHonedEdge-11 — what judges a change is found by a rule and not by a list of names](spec/2026-12-28-spec-TOOL-aHonedEdge-11.md) | 7 | 2 | CLOSED | rev-2 | 2026-12-28 |
| [TOOL-aHonedEdge-12 — what lands is what was graded, under the policy that stands when it lands](spec/2026-12-28-spec-TOOL-aHonedEdge-12.md) | 8 | 2 | CLOSED | rev-2 | 2026-12-28 |
| [TOOL-aHonedEdge-13 — the proof is neither fooled by a moved value nor stopped by a weak witness](spec/2026-12-28-spec-TOOL-aHonedEdge-13.md) | 9 | 2 | CLOSED | rev-2 | 2026-12-28 |
| [TOOL-aHonedEdge-14 — the proof for a gate file is made simple and strict](spec/2026-12-28-spec-TOOL-aHonedEdge-14.md) | 10 | 2 | CLOSED | rev-2 | 2026-12-28 |
| [TOOL-aHonedEdge-16 — the improvement step picks by the plain order](spec/2026-12-28-spec-TOOL-aHonedEdge-16.md) | 11 | 1 | CLOSED | rev-2 | 2026-12-28 |
<!-- /gen:build-units -->

Records: 139 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16.

Ids whose spec moved past its audited revision: none — 0 of 11 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aHonedEdge-1` | no |
| 2 | `TOOL-aHonedEdge-2` | no |
| 3 | `TOOL-aHonedEdge-3` | no |
| 4 | `TOOL-aHonedEdge-4` | no |
| 5 | `TOOL-aHonedEdge-7` | no |
| 6 | `TOOL-aHonedEdge-10` | no |
| 7 | `TOOL-aHonedEdge-11` | no |
| 8 | `TOOL-aHonedEdge-12` | no |
| 9 | `TOOL-aHonedEdge-13` | no |
| 10 | `TOOL-aHonedEdge-14` | no |
| 11 | `TOOL-aHonedEdge-16` | no |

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
| briefs | `2026-12-28-prompt-TOOL-aHonedEdge-4-regrade-brief.md`, `2026-12-28-prompt-TOOL-aHonedEdge-16-spec-brief.md` and 65 more under prompts/ |
| reviews | `2026-12-28-review-TOOL-aHonedEdge-13-diff-review-round3.md` (CLEAN WITH FIXES), `2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md` (CLEAN WITH FIXES) and 1 more under reviews/ |
| deviation | `2026-12-28-build-TOOL-aHonedEdge-16-deviation-31.md`, `2026-12-28-build-TOOL-aHonedEdge-16-deviation-30.md` and 29 more under build/ |
| red-fix | `2026-12-28-build-TOOL-aHonedEdge-12-red-fix-2.md`, `2026-12-28-build-TOOL-aHonedEdge-1-red-fix-3.md` and 1 more under build/ |
| widen | `2026-12-28-build-TOOL-aHonedEdge-12-widen-3.md`, `2026-12-27-build-TOOL-aHonedEdge-3-widen-2.md` and 1 more under build/ |
| research | `2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md`, `2026-12-27-build-TOOL-aHonedEdge-1-dossier-improve.md` |
| logs | `2026-12-28-build-TOOL-aHonedEdge-4-9-regrade-verdicts.json`, `2026-12-28-build-TOOL-aHonedEdge-4-8-moved-lines.py` and 28 more under build/ |
| open asks | `BACKLOG.md`, 5 open |
| card ref | `refs/gov/builds/aHonedEdge/card` |
<!-- /gen:build-routes -->
