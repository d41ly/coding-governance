---
slug: aKeenWhetstone
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-26
ids: PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-2 PLAY-aKeenWhetstone-3
authorized-by: prompt
status: OPEN
---

# aKeenWhetstone — a continuous improvement methodology for gov, and the plans for it tested against each other

## The problem this build exists to solve

Gov reviews a change for defects and lands it. Nothing in gov asks whether the code a change touches could be
smaller, faster or cheaper to run, and nothing acts on such an answer without the owner. The dClosedLoop design
gives Maintain a closed set of safe fixes, all of them bookkeeping, and freezes built work under P19, so an
improvement has no defined entry, proof or exit. The owner's prompt is recorded verbatim under `prompts/`.

## Expected improvements

- One methodology record that states what continuous improvement is, what the evidence says about it, and the
  rules an unattended improvement process has to keep.
- Several plans, differing in mechanism, for running that methodology inside gov beside the dClosedLoop chain.
- A trial that scores every plan on the same real history and the same real code, so the owner picks from numbers.

## Detriments if this is not built

- The expansion starts from an opinion, and its cost on every touch is found out after it ships.
- The process is designed against today's gov and is reworked when the Maintain and Review chain builds land.

## Build-level rules

- A research build: it writes no product code and changes no rule, kit, gate or policy key. Every write stays in
  this build's folder and the generated indexes.
- The process itself is not implemented (owner, in the prompt). An improvement found on real code during the trial
  is measured in a scratch clone and reported, never landed.
- Every number a record states names the instrument that produced it, and the instrument is kept beside it.
- A plan's losing condition is written before its test runs.
- The recommendation is the run's; choosing a plan is the owner's.
- M2 at 04dc1950eb: units 1 and 2 MISSING, specced from the briefs under `prompts/`. Unit 3 was added at once, so
  that the losing conditions are committed before any result exists.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `PLAY-aKeenWhetstone-1` | the methodology: the researched evidence on continuous improvement, structured into one record |
| 2 | `PLAY-aKeenWhetstone-2` | the plans, their losing conditions and the two instruments, committed before any test runs |
| 3 | `PLAY-aKeenWhetstone-3` | the trial run on real history and real code, and the comparison the owner decides from |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-26 · streams playbook
ids PLAY-aKeenWhetstone-1 PLAY-aKeenWhetstone-2 PLAY-aKeenWhetstone-3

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
| briefs | `2026-12-26-prompt-PLAY-aKeenWhetstone-3-spec-brief.md`, `2026-12-26-prompt-PLAY-aKeenWhetstone-2-spec-brief.md` and 7 more under prompts/ |
| research | `2026-12-26-build-PLAY-aKeenWhetstone-1-1-research.md` |
| card ref | `refs/gov/builds/aKeenWhetstone/card` |
<!-- /gen:build-routes -->
