---
slug: dQuickFold
opened: 2026-12-14
ids: TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4 TOOL-dQuickFold-5
authorized-by: prompt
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
  brief names, the suites that grade them (`render_agents.py`'s self-test, `check-memory-hygiene.test.sh`
  and `unattended-build.test.sh`), their kits' READMEs, `help/` pages, the two `memory/gotchas/` classes
  its closing review filed and its own build folder; generated files (`.claude/agents/`,
  `.claude/roles.json`, the codebase map) are re-rendered at reconcile, never merged.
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
| 5 | `TOOL-dQuickFold-5` | the closing review's seven mediums and two lows, batched: the fold verb's unit and routing, the fold commit's README, the plant's and arms' coverage, and AC5 |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 5 unit(s) · node d · opened 2026-12-14 · streams tooling
ids TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4 TOOL-dQuickFold-5

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dQuickFold-1 — `build_records.py fold`: an editorial or additive deviation fold as one deterministic verb](spec/2026-12-14-spec-TOOL-dQuickFold-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dQuickFold-3 — the agent transcript walk reads a `SubagentHandback` message as the agent's return text](spec/2026-12-14-spec-TOOL-dQuickFold-3.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dQuickFold-4 — pinned-facts joins the spec writer's gates and the role-gate arm's allowlist for it](spec/2026-12-14-spec-TOOL-dQuickFold-4.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-14 |
| [TOOL-dQuickFold-2 — the unit harness's fold order runs the fold verb first, and the spec writer only on its refusal](spec/2026-12-14-spec-TOOL-dQuickFold-2.md) | 2 | 2 | CLOSED | rev-1 | 2026-12-14 |
| [TOOL-dQuickFold-5 — the closing review's seven mediums and two lows, batched: the fold verb's unit and routing, the fold commit's README, the plant's and arms' coverage, and AC5](spec/2026-12-14-spec-TOOL-dQuickFold-5.md) | 3 | 2 | CLOSED | rev-3 | 2026-12-14 |
<!-- /gen:build-units -->

Records: 54 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4 TOOL-dQuickFold-5.

Ids whose spec moved past its audited revision: none — 0 of 5 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dQuickFold-1`, `TOOL-dQuickFold-3`, `TOOL-dQuickFold-4` | yes |
| 2 | `TOOL-dQuickFold-2` | no |
| 3 | `TOOL-dQuickFold-5` | no |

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
| briefs | `2026-12-14-prompt-TOOL-dQuickFold-5-fold.md`, `2026-12-14-prompt-TOOL-dQuickFold-5-fold-2.md` and 20 more under prompts/ |
| reviews | `2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-14-build-TOOL-dQuickFold-5-deviation-8.md`, `2026-12-14-build-TOOL-dQuickFold-5-deviation-7.md` and 6 more under build/ |
| override | `2026-12-19-build-TOOL-dQuickFold-5-override-2.md`, `2026-12-14-build-TOOL-dQuickFold-5-override-1.md` |
| disposition | `2026-12-19-build-TOOL-dQuickFold-5-disposition-3.md`, `2026-12-19-build-TOOL-dQuickFold-5-disposition-2.md` and 1 more under build/ |
| widen | `2026-12-19-build-TOOL-dQuickFold-5-widen-2.md`, `2026-12-14-build-TOOL-dQuickFold-5-widen-1.md` |
| leg-tail | `2026-12-14-build-TOOL-dQuickFold-1-leg-tail-9.md`, `2026-12-14-build-TOOL-dQuickFold-1-leg-tail-8.md` and 7 more under build/ |
| flake | `2026-12-14-build-TOOL-dQuickFold-1-flake-2.md`, `2026-12-14-build-TOOL-dQuickFold-1-flake-1.md` |
| logs | `2026-12-14-build-TOOL-dQuickFold-5-1-acceptance-ledger.md`, `2026-12-14-build-TOOL-dQuickFold-4-1-acceptance-ledger.md` and 3 more under build/ |
| card ref | `refs/gov/builds/dQuickFold/card` |
<!-- /gen:build-routes -->
