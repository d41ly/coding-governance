# TOOL-dWellOiledMachine-17 deviation 1336 — TOOL-dWellOiledMachine-17's spec revised past rev-5

**Serves:** deviation TOOL-dWellOiledMachine-17

- **Departs from:** `TOOL-dWellOiledMachine-17@rev-5`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-17`'s spec as its header at rev-5 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-5, oldest first: at 3fc89ad0f, spec 17 rev-6 aligns with the base its siblings built, and unit 17 moves DEFERRED to INPROGRESS.
- **Cause:** external
- **Reason:** the commit 3fc89ad0f gives it, quoted in part: Unit 17 was specced at base 0689e7fa. Since then unit 20 built the point registry and its runtime points registry leg, and unit 16 moved scan_secrets into tools/runtime/redaction.py. The code spec 17 cited by bare line had moved, and check-spec-tokens --spec redded it: its Files touched names tools/runtime/grants.py, which that leg guards, and its section 7 leg line did not name the leg …
- **Evidence:** TOOL-dWellOiledMachine-17's spec changed at 3fc89ad0f, not an ancestor of its first pass 4bc4aaf90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-05-prompt-TOOL-dWellOiledMachine-17-built-base-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
