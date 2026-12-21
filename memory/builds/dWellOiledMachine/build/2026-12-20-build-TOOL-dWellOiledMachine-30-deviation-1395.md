# TOOL-dWellOiledMachine-30 deviation 1395 — TOOL-dWellOiledMachine-30's spec revised past rev-4

**Serves:** deviation TOOL-dWellOiledMachine-30

- **Departs from:** `TOOL-dWellOiledMachine-30@rev-4`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-30`'s spec as its header at rev-4 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-4, oldest first: at 146e0747d, the chain's ask fold — 11 builds' specs build their own asks; at 3631630f7, fork sweep batches 43, 39 and 16 — 13 specs READY, 32 F7 and 48 F8 parked.
- **Cause:** external
- **Reason:** the commit 146e0747d gives it, quoted in part: The owner asked on 2026-12-04, "Can we amend the build specs that will stall to build all the asks in their own units?", scope "All 11 builds". Five read-only reviewers tabled every cross-build dependency of the 11 unbuilt chain builds against 418a4dfed; thirteen spec writers, each framed by a prompt writer, folded each OWN wait into a unit of the waiting build and re-cited each landed or ancestor-built row …
- **Evidence:** TOOL-dWellOiledMachine-30's spec changed at 146e0747d, not an ancestor of its first pass 05478df90; TOOL-dWellOiledMachine-30's spec changed at 3631630f7, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-04-prompt-TOOL-dWellOiledMachine-16-fork-sweep-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
