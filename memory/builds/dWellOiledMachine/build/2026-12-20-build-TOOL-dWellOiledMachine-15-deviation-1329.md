# TOOL-dWellOiledMachine-15 deviation 1329 — TOOL-dWellOiledMachine-15's spec revised past rev-4

**Serves:** deviation TOOL-dWellOiledMachine-15

- **Departs from:** `TOOL-dWellOiledMachine-15@rev-4`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-15`'s spec as its header at rev-4 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-4, oldest first: at bf3a32d78, spec 15 rev-5 aligns with the base its siblings built, and unit 15 moves DEFERRED to INPROGRESS.
- **Cause:** external
- **Reason:** the commit bf3a32d78 gives it, quoted in part: Unit 15 was specced at base 0689e7fa. Since then unit 20 built the point registry and its runtime points registry leg, unit 16 moved scan_secrets into tools/runtime/redaction.py, unit 61 built resolve_node_home, and unit 13 built hosts.py, whose REMOTE_TIME_READERS names the http-date reader this unit implements …
- **Evidence:** TOOL-dWellOiledMachine-15's spec changed at bf3a32d78, not an ancestor of its first pass 4bc4aaf90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-05-prompt-TOOL-dWellOiledMachine-15-built-base-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
