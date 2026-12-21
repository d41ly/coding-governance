# TOOL-dWellOiledMachine-28 deviation 1386 — TOOL-dWellOiledMachine-28's spec revised past rev-7

**Serves:** deviation TOOL-dWellOiledMachine-28

- **Departs from:** `TOOL-dWellOiledMachine-28@rev-7`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-28`'s spec as its header at rev-7 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-7, oldest first: at 5782dd91c, spec 28 at rev-8 — mail-notice moves into the runtime kit as a fourth pack.
- **Cause:** builder discovery
- **Reason:** the commit 5782dd91c gives it, quoted in part: Unit 28's builder handed the unit back unbuilt at 743a2a017: tools/unattended/mail-notice.js (KICK-dKeptSession-21, post-dating spec 28's base) is a live PostToolUse pack that loads run-lease.js from its own directory, which spec 28 rev-7 moves out of the unattended kit. The main loop resolved the fork by M3 to moving mail-notice with the other three hooks …
- **Evidence:** TOOL-dWellOiledMachine-28's spec changed at 5782dd91c, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-16-prompt-TOOL-dWellOiledMachine-28-mail-notice-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
