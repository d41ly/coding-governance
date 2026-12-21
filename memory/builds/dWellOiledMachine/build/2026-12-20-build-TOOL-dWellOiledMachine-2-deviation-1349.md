# TOOL-dWellOiledMachine-2 deviation 1349 — TOOL-dWellOiledMachine-2's spec revised past rev-8

**Serves:** deviation TOOL-dWellOiledMachine-2

- **Departs from:** `TOOL-dWellOiledMachine-2@rev-8`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-2`'s spec as its header at rev-8 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-8, oldest first: at 00354069f, adopt TOOL-dWellOiledMachine-974 by rescope, revise spec 2 to consume it, and amend spec 964 for its hand-back.
- **Cause:** builder discovery
- **Reason:** the commit 00354069f gives it, quoted in part: Unit 2's builder handed its spec back: S6 calls `policy.py lists --check/--write <population> --derived <file>`, an arm not built (ask KICK-dKeptSession-90). This run adopts TOOL-dWellOiledMachine-974, a thin adapter over check_shrink_list and write_shrink_list closing that ask, and spec 2 rev-9 consumes from it …
- **Evidence:** TOOL-dWellOiledMachine-2's spec changed at 00354069f, not an ancestor of its first pass 4bc4aaf90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-06-prompt-TOOL-dWellOiledMachine-974-adopt-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
