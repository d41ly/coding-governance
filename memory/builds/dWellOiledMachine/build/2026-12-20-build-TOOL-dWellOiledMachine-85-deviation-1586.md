# TOOL-dWellOiledMachine-85 deviation 1586 — TOOL-dWellOiledMachine-85's spec revised past rev-4

**Serves:** deviation TOOL-dWellOiledMachine-85

- **Departs from:** `TOOL-dWellOiledMachine-85@rev-4`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-85`'s spec as its header at rev-4 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-4, oldest first: at ba8c0ccda, spec 85 closes at rev-5 with S4 and AC4 dropped under P19, and its ledger cites P19 for the positional red. What it gives up: S4 and AC4 dropped.
- **Cause:** builder discovery
- **Reason:** the commit ba8c0ccda gives it, quoted in part: Unit 85's pass (839929f91) built S1 to S3 and handed S4 back, because spec 33 is CLOSED and frozen. The read-time fallback in commit_keys.py and unit 992's node_salt upgrade step carry the migration S4 wanted spec 33 to name …
- **Evidence:** TOOL-dWellOiledMachine-85's spec changed at ba8c0ccda, not an ancestor of its first pass 839929f91.
- **Risk:** loosening
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-17-prompt-TOOL-dWellOiledMachine-85-rev5-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
