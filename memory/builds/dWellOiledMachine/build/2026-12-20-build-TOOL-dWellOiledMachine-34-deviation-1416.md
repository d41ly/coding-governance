# TOOL-dWellOiledMachine-34 deviation 1416 — TOOL-dWellOiledMachine-34's spec revised past rev-6

**Serves:** deviation TOOL-dWellOiledMachine-34

- **Departs from:** `TOOL-dWellOiledMachine-34@rev-6`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-34`'s spec as its header at rev-6 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-6, oldest first: at 392cbf06c, TOOL-dWellOiledMachine-975 builds the roles-kit read verbs, and spec 7 rev-7 builds after them.
- **Cause:** builder discovery
- **Reason:** the commit 392cbf06c gives it, quoted in part: Unit 7's builder handed rev-6 back before any write (wf_e18ec9c8-e01): it reads handoff.py stage-rows, handoff.py agents --json and the session_glob_py block, and none exists at HEAD. The new unit 975 (order 32) builds both verbs over derive_stage_rows and load_run_journal, answering TOOL-dBoundRoles-112 and unit 30's F3 (b). Spec 7 rev-7 points S1, S6 and S7 at them and folds the builder's three findings …
- **Evidence:** TOOL-dWellOiledMachine-34's spec changed at 392cbf06c, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-13-prompt-TOOL-dWellOiledMachine-7-handback-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
