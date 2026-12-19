**Serves:** research PLAY-dClosedLoop-1
**Caused-by:** PLAY-dClosedLoop-1

# The owner's ruling on the ask fold's six chain edges, 2026-12-04

Node d, 2026-12-04, on `land/dClosedLoop-askfold-1204` at `146e0747d`.

## The question

The ask fold held the rows whose deliverable belongs to a sibling chain build that is not an ancestor of the waiting build. The table, with each edge's measured cost, is in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md` under "Held for the owner: six chain edges". The main loop asked:

> Do you approve chain edges E1 to E6, with a deviation record for each?

## The answer

> Yes, approve E1–E6

— the owner, 2026-12-04.

## What it decides

Decision PLAY-dClosedLoop-1005. Each waiting build gains the parent below in v2's `[chain]` Parents column and in its README's `parents:`. Each edge has one deviation record in the waiting build's `build/` folder.

| Edge | The waiting build gains parent | Deviation record |
|---|---|---|
| E1 | dCalibratedLens ← dShippedRelease | TOOL-dCalibratedLens-3 deviation 482 |
| E2 | dRankedPlan ← dWellOiledMachine | TOOL-dRankedPlan-10 deviation 832 |
| E3 | dIndexedDesign ← dFurnishedOrders | TOOL-dIndexedDesign-14 deviation 532 |
| E4 | dFurnishedOrders ← dLinkedLibrary | TOOL-dFurnishedOrders-18 deviation 612 |
| E5 | dMindYourWords ← dTendedCadence | TOOL-dMindYourWords-16 deviation 522 |
| E6 | dRankedPlan ← dIndexedDesign | TOOL-dRankedPlan-3 deviation 833 |

The held rows then fold as each row's Change cell states: the waiting unit re-cites to the ancestor unit that builds the deliverable, and drops its wait.
