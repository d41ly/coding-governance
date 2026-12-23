---
slug: dUncutBrief
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-23
ids: TOOL-dUncutBrief-1 TOOL-dUncutBrief-2
authorized-by: slug
status: OPEN
caused-by: 2f4a4da0-1fe2-4c96-a48a-807e3825200d
---

# dUncutBrief — a brief's limitations and a framing's stop list reach the role whole

## The problem this build exists to solve
The kickoff's brief skeleton writes a `### Limitations` section, and no role's `reads` names it, so
`handoff.py render` hands a role every other sub-head and drops that one without a word. In build
dSteadyHold the owner's limits had to be repeated elsewhere. In the same build a prompt writer's stop
list reached the spec writer as its opening words alone, `Stop once all of these hold:`: the reader of a
return written as `key: value` lines keeps one line per field and drops the rest. The task and the
brief are recorded under `prompts/`.

## Expected improvements
- Each role that reads a brief is handed its limitations verbatim, or told on the `Not supplied` line that the brief has none.
- A multi-line field of a `key: value` return is read whole.

## Detriments if this is not built
- A limit the owner set binds nobody the build spawns, and nothing says it was dropped.
- A role is handed a stop condition that names no condition.

## Build-level rules
- This README carries no grant key, so it grants nothing that a spec does not; merge and push wait for the owner's explicit ask.
- The roles adopter self-test is a held suite: it runs only on the owner's typed `slow suites:`, else named owed.
- No spec audit is declared.
- M2 at de682d1f: units 1 and 2 MISSING. Both edit `tools/roles/roles_lib.py` and `tools/roles/README.md`, so they run in order.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dUncutBrief-1` | `brief:limitations` joins the closed `reads` vocabulary, and every role that reads a brief reads it as optional |
| 2 | `TOOL-dUncutBrief-2` | the `key: value` return reader keeps a text field's continuation lines, so a framing's stop list renders whole |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-23 · streams tooling
ids TOOL-dUncutBrief-1 TOOL-dUncutBrief-2

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 1 bound to this build, across 1 record folder(s).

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
| briefs | `2026-12-23-prompt-TOOL-dUncutBrief-1-brief.md` |
| card ref | `refs/gov/builds/dUncutBrief/card` |
<!-- /gen:build-routes -->
