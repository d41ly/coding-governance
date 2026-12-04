**Serves:** research PLAY-dClosedLoop-1
**Caused-by:** PLAY-dClosedLoop-1

# The chain's ask fold of 2026-12-04: the rules each build's ask table is folded by

Node d, 2026-12-04, on `land/dClosedLoop-askfold-1204` at `418a4dfed`. The owner asked, "Can we amend the build specs that will stall to build all the asks in their own units?", and chose the scope "All 11 builds". The 11 are dLinkedLibrary, dWellOiledMachine, dFurnishedOrders, dIndexedDesign, dRankedPlan, dShippedRelease, dTendedCadence, dMindYourWords, dCalibratedLens, dScopedBuild and dConvergedCharter.

## Why a wait stalls

A unit that waits on another build's unbuilt deliverable cannot reach a terminal status. `--dispatch` then refuses every later order, and a unit added by a landed spec run cannot be carried forward again. dBoundRoles' run stopped that way at 38 of 59 (`318e20c91`).

## The tables

Five read-only `gov-reviewer` agents classified every dependency of the 11 builds' open specs against `418a4dfed`: 216 rows, 120 WAIT (DERIVED from the readers' returns, after the main loop reclassified dConvergedCharter's row 4 as LANDED). Each build's table is `memory/builds/<build>/build/2026-12-04-build-<family>-<build>-1-askfold.md`. Its Fold column applies the rules below.

## The fold rules

- **LANDED:** the deliverable serves at HEAD. The spec re-cites the fork to the `path#symbol` and drops the wait.
- **CHAIN-BUILT:** an ancestor chain build's spec builds it. No edit.
- **OWN:** the waiting build's home unit (its earliest reader, as the reader proposed) gains a scope item that builds the deliverable. The item extends the landed code, or the code an ancestor build specs. Its acceptance criterion is the ask's accept line. Every other reader consumes it from the home unit. The fork's resolution withdraws the ask. A filed ask row is closed by the build run when the home unit lands. A home that would need a new unit is returned to the main loop, never written by a spec writer.
- **ANCESTOR:** the same deliverable is folded into an ancestor in the 11 under OWN. The descendant re-cites to that ancestor unit and drops its ask.
- **SHARED-WOM:** dShippedRelease (DEPL-dShippedRelease-7, its session period ask) and dTendedCadence (TOOL-dTendedCadence-2, ask TOOL-dTendedCadence-29) both need a session period kind for cadence rows, and neither is the other's ancestor. Decided: their common ancestor dWellOiledMachine builds it once. TOOL-dWellOiledMachine-13 (order 8, which builds `derive_period`) gains the kind `every-session`, keyed by `GOV_SESSION_ID`. TOOL-dWellOiledMachine-59 (order 56, which grades cadence rows) admits that period and an optional `period-key` row field. Both readers re-cite to those units. The name `every-session` follows `every-n-landings`, the other count-shaped kind in the 11 builds' specs.
- **SOFT:** the unit lands with its slot rendering not-installed, so nothing stalls. No edit.
- **OPEN-FORK:** the fork is still open, so the owner's answer places the deliverable. No edit.
- **EDGE-E1 to EDGE-E5** (held as HELD-E1 to HELD-E5 until the owner's ruling): the deliverable belongs to a sibling chain build that was not an ancestor of the waiting build. The owner approved the edges below, so each such row folds as its Change cell states.

## Six chain edges, approved by the owner

v2's `[chain]` is frozen since the baseline at `59ff8f2ac`, and every change to it is a deviation record approved by its risk. So the edges below were the owner's decision. The owner approved all six on 2026-12-04, "Yes, approve E1–E6": decision PLAY-dClosedLoop-1005, recorded in `memory/builds/dClosedLoop/prompts/2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges.md`, with one deviation record per edge in the waiting build's `build/` folder. The Parents column of v2's `[chain]` and each waiting build's README `parents:` carry them; the column is outside every clause, so no clause hash moved.

| Edge | The waiting build gains parent | The rows it serves |
|---|---|---|
| E1 | dCalibratedLens ← dShippedRelease | units 3 and 11: the landing records (DEPL-dShippedRelease-1), their `core` field (-13), and the release exit record (-15) |
| E2 | dRankedPlan ← dWellOiledMachine | unit 10: the fixed row of `item.entry.intake`, which dWellOiledMachine declares |
| E3 | dIndexedDesign ← dFurnishedOrders | unit 14: the `bug-classes` work-order slot, TOOL-dFurnishedOrders-4 S2 |
| E4 | dFurnishedOrders ← dLinkedLibrary | unit 18: the `feature` namespace row with role `selects`, and the feature-tag reader dLinkedLibrary folds |
| E5 | dMindYourWords ← dTendedCadence | TOOL-dTendedCadence-18: TOOL-dMindYourWords-16's legs built on that unit's `run_signal_leg` |
| E6 | dRankedPlan ← dIndexedDesign | the witness-reader contract TOOL-dIndexedDesign-1 builds under OWN, which dRankedPlan's stand-in item reads |

**The cost, measured.** The chain schedule (`2026-10-20-build-PLAY-dClosedLoop-1-schedule.py`) ran against a probe commit of v2 carrying each edge alone, and then all six. The probe commit was never on a branch. On the two-node schedule the makespan stays at 98 units in every case (DERIVED: the schedule script's output over each probe). With unlimited nodes it moves from 80 to 88 (E1) and 90 (E2, or all six).

**Without the edges,** each held row would have folded under OWN, the waiting build building a second copy of a deliverable that a sibling spec already builds.

## Outcome

Thirteen `gov-spec-writer` agents, each framed by a `gov-prompt-writer` agent, revised the 11 builds' specs in place. Each handoff, brief and return sits in its build's `prompts/` folder. Each build's table record now ends with a Fold outcome section: its ask rows to close, the rows left for the owner, and what the writers left as found.

- **No wait on a sibling build remains in a revised spec**, except the rows below, none of which stalls a run.
- **Rows left for the owner**, with nothing stalling on them:
  - dShippedRelease rows 5 and 9 (asks DEPL-dShippedRelease-37 and -40);
  - dScopedBuild rows 1, 5 and 6 (asks TOOL-dScopedBuild-20, -19 and -22);
  - dLinkedLibrary unit 16 §8 F5;
  - dFurnishedOrders row 12, the item feature-tag reader no spec builds;
  - dRankedPlan unit 16 §8 F6, and whether entry.orient's need on `item.entry.intake` takes a fallback.
- **The main loop's follow-ups** went through the writers that made the edits, inside the same revs:
  - an edge pair between DEPL-dShippedRelease-13 and -69;
  - three stale lines in DEPL-dShippedRelease-22, -23 and -25;
  - TOOL-dMindYourWords-9's leg-factory re-cite;
  - PLAY-dConvergedCharter-10, re-cited once row 4 read as landed;
  - the record count in TOOL-dWellOiledMachine-32 and the subprocess bound in TOOL-dTendedCadence-15, pinned.
- **After the owner's edge ruling,** the writers of the six waiting builds folded every held row in a second pass, each spec with one new rev bump naming the owner record and its deviation. Two rows the table had wrongly placed under E4 and E3 were re-judged: dFurnishedOrders row 12 reads SOFT, since no dLinkedLibrary spec builds its reader, and dIndexedDesign unit 14 builds ask TOOL-dIndexedDesign-28's carry itself. TOOL-dWellOiledMachine-4 now declares `item.entry.intake`, which TOOL-dRankedPlan-10's fixed row needs.
