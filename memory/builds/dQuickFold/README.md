---
slug: dQuickFold
opened: 2026-12-14
ids: TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4
authorized-by: prompt
status: OPEN
---

# dQuickFold — a spec fold with no agent, a hand-back the renderer can read, and pinned-facts in the spec writer's gates

## The problem this build exists to solve

In dFreeFlow, folding one editorial deviation record into a CLOSED spec, a rev bump and one section 9
line, took a fold record, a prompt writer, a spec writer, a card re-route and a plain-text retry. Every
prompt writer handed back through the hand-back tool, which leaves no plain text, so
`handoff.py render --framed-by` failed until the agent was messaged to repeat its return. The spec
writer's folds redded the pinned-facts leg twice, because pinned-facts is not among its gates.
The owner's prompt and the brief are recorded under `prompts/`.

## Expected improvements

- An editorial or additive fold is one deterministic command, with no agent spawned.
- A prompt writer's hand-back renders under `--framed-by` the first time.
- A spec writer's unpinned figure is caught by its own gates, before a pass leg reds it.

## Detriments if this is not built

- Each mechanical fold keeps costing two agents and minutes of wall time.
- Every prompt-writer spawn keeps costing a message round trip.
- Spec-writer folds keep redding pinned-facts after the spec is CLOSED.

## Build-level rules

- File ownership is exclusive across the sibling sessions: this build writes only the five files its
  brief names, their kits' READMEs, `help/` pages and its own build folder; generated files are
  re-rendered at reconcile, never merged.
- No new gate manifest row: pinned-facts reaches the spec writer through a leg the manifest already has.
- Classification at BASE (M2): units 1 to 4 MISSING; unit 2 follows unit 1, and units 1, 3 and 4 are
  disjoint.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dQuickFold-1` | `build_records.py fold <record>`: the editorial or additive fold as one deterministic verb |
| 2 | `TOOL-dQuickFold-2` | the unit harness's fold order runs the verb first, the spec writer only on its refusal |
| 3 | `TOOL-dQuickFold-3` | the agent transcript walk reads a `SubagentHandback` message as the agent's return text |
| 4 | `TOOL-dQuickFold-4` | pinned-facts joins the spec writer's gates and the role-gate arm's allowlist for it |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-14 · streams tooling
ids TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 5 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md`, `2026-12-14-prompt-TOOL-dQuickFold-1-brief.md` and 2 more under prompts/ |
| disposition | `2026-12-14-build-TOOL-dQuickFold-1-disposition-1.md` |
| card ref | `refs/gov/builds/dQuickFold/card` |
<!-- /gen:build-routes -->
