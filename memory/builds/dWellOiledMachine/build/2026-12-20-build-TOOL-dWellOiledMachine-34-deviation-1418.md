# TOOL-dWellOiledMachine-34 deviation 1418 — TOOL-dWellOiledMachine-34's spec revised past rev-8

**Serves:** deviation TOOL-dWellOiledMachine-34

- **Departs from:** `TOOL-dWellOiledMachine-34@rev-8`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-34`'s spec as its header at rev-8 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-8, oldest first: at 44927363a, TOOL-dWellOiledMachine-34 rev-9 re-points tether's home, counts the health producer, and narrows the health-logs row.
- **Cause:** builder discovery
- **Reason:** the commit 44927363a gives it, quoted in part: The rev-8 builder (wf_d22a7cd7-b51) handed the unit back before its first write: tether.py#resolve_home derives the common dir from the health log's folder, runlog selftest pins four PRODUCER_FILES, and the record-kinds health-logs row names the retired home. Rev-9 folds all three; its new fork F7 moves a node's old health.log to runlog/health.v0.log at the bar, resolved under principle.p18
- **Evidence:** TOOL-dWellOiledMachine-34's spec changed at 44927363a, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-13-prompt-TOOL-dWellOiledMachine-34-rev9-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
