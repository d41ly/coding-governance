---
slug: aWarnedSuite
node: a
opened: 2026-11-17
streams: tooling
roster: TOOL
ids: TOOL-aWarnedSuite-1 TOOL-aWarnedSuite-2 TOOL-aWarnedSuite-3
---

# aWarnedSuite — a slow self-test suite starts under an agent only on the owner's typed opt-in

## The problem this build exists to solve

Agents start slow self-test suites on their own. In aTrimmedWait the main loop ran the driver suite
`tools/unattended/unattended.test.sh` about five times, 6 to 8 h each on node a. It launched each run
from inside a scratchpad wrapper script, where `gate-guard.js` row D6 cannot see it. The instructions
themselves order these runs: briefs, the build method and the workflow grounds all send suite and
RED-first verdicts to the main loop at the close. The owner's ruling and the brief are in `prompts/`.

## Expected improvements

- A slow suite launched by an agent without the owner's typed opt-in refuses to start, warns that it is owed and says what it would cover, whatever wraps the launch.
- The owner opts in by typing a phrase in chat. An agent cannot type a user prompt.
- Every instruction carrier says to warn, not to run.

## Detriments if this is not built

- Hours of node time keep going to suite runs that nobody asked for.
- Every new wrapper shape is another hole in a textual guard.
- The carriers keep ordering runs that the owner has forbidden.

## Build-level rules

- **Classification (M2)**: three units, MISSING at open, Tier-2: a new owner-grant contract that several kits share, the suites and runners carrying it, and the instruction carriers.
- **No agent runs a slow suite in this build**, in any form, without the owner's typed word for that run. A staged break uses a fixture suite that carries the refusal block, never a real slow suite.
- No landing and no push without the owner's explicit ask.
- No spec audit: the owner declined it at kickoff.

## Parked decisions

None.

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aWarnedSuite-1` | the owner's typed phrase mints a one-run grant, and one shared refusal block refuses an agent-launched slow suite without it |
| 2 | `TOOL-aWarnedSuite-2` | every slow suite and runner carries the block, and a gate derives the slow set and reds a carrier that lacks it |
| 3 | `TOOL-aWarnedSuite-3` | every instruction carrier says warn, run only on the owner's word |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 3 unit(s) · node a · opened 2026-11-17 · streams tooling
ids TOOL-aWarnedSuite-1 TOOL-aWarnedSuite-2 TOOL-aWarnedSuite-3

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aWarnedSuite-1 — the owner's typed phrase mints a one-session grant, and one shared refusal block refuses an agent-launched slow suite without it](spec/2026-11-17-spec-TOOL-aWarnedSuite-1.md) | 1 | 2 | INPROGRESS | rev-1 | 2026-11-17 |
| [TOOL-aWarnedSuite-2 — every slow suite and runner carries the refusal block, and a gate derives the slow set and reds a carrier that lacks it](spec/2026-11-17-spec-TOOL-aWarnedSuite-2.md) | 2 | 2 | SPECCED | rev-1 | 2026-11-17 |
| [TOOL-aWarnedSuite-3 — every instruction carrier says to warn that a slow suite is owed, and to run it only on the owner's typed opt-in](spec/2026-11-17-spec-TOOL-aWarnedSuite-3.md) | 3 | 2 | SPECCED | rev-2 | 2026-11-17 |
<!-- /gen:build-units -->

Records: 3 bound to this build, across 2 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aWarnedSuite-1 TOOL-aWarnedSuite-2 TOOL-aWarnedSuite-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aWarnedSuite-1` | no |
| 2 | `TOOL-aWarnedSuite-2` | no |
| 3 | `TOOL-aWarnedSuite-3` | no |
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->
