---
slug: aHonedEdge
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-27
ids: TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4
authorized-by: prompt
status: OPEN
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
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-27 · streams tooling
ids TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 10 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-27-prompt-TOOL-aHonedEdge-4-spec-brief.md`, `2026-12-27-prompt-TOOL-aHonedEdge-3-spec-brief.md` and 7 more under prompts/ |
| research | `2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md` |
| card ref | `refs/gov/builds/aHonedEdge/card` |
<!-- /gen:build-routes -->
