# TOOL-dWellOiledMachine-68 deviation 1567 — TOOL-dWellOiledMachine-68's spec revised past rev-1

**Serves:** deviation TOOL-dWellOiledMachine-68

- **Departs from:** `TOOL-dWellOiledMachine-68@rev-1`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-68`'s spec as its header at rev-1 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-1, oldest first: at 136fcc525, spec 68 rev-3 aligns with the base unit 14 built, and unit 68 moves DEFERRED to INPROGRESS.
- **Cause:** external
- **Reason:** the commit 136fcc525 gives it, quoted in part: Unit 68 was specced at base 0689e7fa. Since then unit 14 built the {skill_home} token, GOV_SKILL_HOME and harness.py#check_install_targets, and re-pointed five Skill rows and their adopters. At this base harness.py --check-targets refuses exactly the six values unit 68 re-points. Spec 68's S4 and AC3 edited spec 14, which is CLOSED, and its code citations were bare line numbers that had drifted …
- **Evidence:** TOOL-dWellOiledMachine-68's spec changed at 136fcc525, past its audited revision rev-1 (089c397aa).
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the commit 136fcc525 carries, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
