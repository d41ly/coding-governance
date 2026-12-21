# TOOL-dWellOiledMachine-22 deviation 1359 — TOOL-dWellOiledMachine-22's spec revised past rev-4

**Serves:** deviation TOOL-dWellOiledMachine-22

- **Departs from:** `TOOL-dWellOiledMachine-22@rev-4`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-22`'s spec as its header at rev-4 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-4, oldest first: at 6366befea, spec 22 rev-5 aligns with the base its siblings built, and unit 22 moves DEFERRED to INPROGRESS.
- **Cause:** external
- **Reason:** the commit 6366befea gives it, quoted in part: Unit 22 was specced at base 0689e7fa, before unit 20 built the point registry and before TOOL-dTotalRecall-16 and PLAY-dOrderedCharter-22's member-field arm were built. Its S2 let a point row's purpose be the pending inline table, which tag_index.py#read_toml_field reads as no purpose, so the point namespace's purpose arm would red any row that carried it …
- **Evidence:** TOOL-dWellOiledMachine-22's spec changed at 6366befea, not an ancestor of its first pass 4bc4aaf90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-05-prompt-TOOL-dWellOiledMachine-22-built-base-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
