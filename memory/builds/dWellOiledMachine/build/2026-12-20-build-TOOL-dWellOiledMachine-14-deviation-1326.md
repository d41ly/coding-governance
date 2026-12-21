# TOOL-dWellOiledMachine-14 deviation 1326 — TOOL-dWellOiledMachine-14's spec revised past rev-6

**Serves:** deviation TOOL-dWellOiledMachine-14

- **Departs from:** `TOOL-dWellOiledMachine-14@rev-6`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-14`'s spec as its header at rev-6 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-6, oldest first: at 2c49eaee2, spec 14 rev-7 folds its build divergence, each fork resolved by the build method's fork rule.
- **Cause:** builder discovery
- **Reason:** the commit 2c49eaee2 gives it, quoted in part: Unit 14's builder handed spec 14 rev-6 back unbuilt in workflow run wf_2197e3c7-906, its pass committing nothing. The roles kit's descriptor lands the role index .claude/roles.json, which sits under none of the three install targets S5 declared, so S8's check refused it and AC6's tree half could never exit 0. The runlog and unattended Skill rows are re-pointed only by unit 68 …
- **Evidence:** TOOL-dWellOiledMachine-14's spec changed at 2c49eaee2, not an ancestor of its first pass 4bc4aaf90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-05-prompt-TOOL-dWellOiledMachine-14-divergence-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
