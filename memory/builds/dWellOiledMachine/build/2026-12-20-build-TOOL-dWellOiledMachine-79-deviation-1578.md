# TOOL-dWellOiledMachine-79 deviation 1578 — TOOL-dWellOiledMachine-79's spec revised past rev-7

**Serves:** deviation TOOL-dWellOiledMachine-79

- **Departs from:** `TOOL-dWellOiledMachine-79@rev-7`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-79`'s spec as its header at rev-7 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-7, oldest first: at f67e99335, spec 79 rev-8, the items its first pass could not build re-specced. What it gives up: S15 and AC15 dropped.
- **Cause:** builder discovery
- **Reason:** the commit f67e99335 gives it, quoted in part: S10 keeps the unit fence and lists the driver; S15 is dropped because GOV_HARNESS_TABLES is defined; S47 lands in all five gov_ref_sh copies; AC43 reads the size gate's limit row; every edit to a CLOSED spec is dropped (P19); S50 carries the old node-salt target by an upgrade step and S51 removes the stale parity comments. Carries the rev-8 brief, both prompt records and the fix pass's converged row
- **Evidence:** TOOL-dWellOiledMachine-79's spec changed at f67e99335, not an ancestor of its first pass 894f2c84d.
- **Risk:** loosening
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-16-prompt-TOOL-dWellOiledMachine-79-rev8-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
