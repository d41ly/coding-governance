# TOOL-dWellOiledMachine-36 deviation 1426 — TOOL-dWellOiledMachine-36's spec revised past rev-6

**Serves:** deviation TOOL-dWellOiledMachine-36

- **Departs from:** `TOOL-dWellOiledMachine-36@rev-6`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-36`'s spec as its header at rev-6 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-6, oldest first: at 2968fc365, spec 36 rev-7 aligns with the base its siblings built, and unit 36 moves DEFERRED to INPROGRESS.
- **Cause:** external
- **Reason:** the commit 2968fc365 gives it, quoted in part: Unit 36 was specced at base 0689e7fa. Since then units 1, 14, 15 and 20 built launch_act, read_capability with CAPABILITY_NAMES, write_node_fact and the runtime points registry leg. check-spec-tokens --spec red spec 36 on that leg, and spike.py#write_rows rewrote the whole claude-code table, so a spike run would drop every row S4 writes …
- **Evidence:** TOOL-dWellOiledMachine-36's spec changed at 2968fc365, not an ancestor of its first pass 4bc4aaf90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-05-prompt-TOOL-dWellOiledMachine-36-built-base-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
