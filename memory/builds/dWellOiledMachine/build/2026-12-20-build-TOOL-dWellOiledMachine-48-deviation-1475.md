# TOOL-dWellOiledMachine-48 deviation 1475 — TOOL-dWellOiledMachine-48's spec revised past rev-4

**Serves:** deviation TOOL-dWellOiledMachine-48

- **Departs from:** `TOOL-dWellOiledMachine-48@rev-4`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-48`'s spec as its header at rev-4 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-4, oldest first: at 3631630f7, fork sweep batches 43, 39 and 16 — 13 specs READY, 32 F7 and 48 F8 parked.
- **Cause:** design defect
- **Reason:** the commit 3631630f7 gives it, quoted in part: Batch 43 (43 4 27 48 49): thirteen forks resolved at rungs 2 and 3; 48 F8 parked, no survivor of veto 1: BUILD_SLUG_RE reads `project` as a build slug, so read_mailbox takes it as build:project. Batch 39 (39 23 58 19 30): every fork resolved at rung 3; 19 F5 and 30 F4 return an AMEND, a new unit building the shape-run kind's act form, which 19 S6 and 30 S5 consume …
- **Evidence:** TOOL-dWellOiledMachine-48's spec changed at 3631630f7, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
