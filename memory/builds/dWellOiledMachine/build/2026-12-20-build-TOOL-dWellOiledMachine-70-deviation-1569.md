# TOOL-dWellOiledMachine-70 deviation 1569 — TOOL-dWellOiledMachine-70's spec revised past rev-1

**Serves:** deviation TOOL-dWellOiledMachine-70

- **Departs from:** `TOOL-dWellOiledMachine-70@rev-1`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-70`'s spec as its header at rev-1 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-1, oldest first: at 54b9d4cdc, every live spec touching the runtime kit names unit 1's runtime selftest leg in §7; at 0cf1d69d7, TOOL-dWellOiledMachine-70 rev-4 names four guard legs, reads the slot ledger and locks as built, and leaves CLOSED spec 9 untouched.
- **Cause:** builder discovery
- **Reason:** the commit 54b9d4cdc gives it, quoted in part: Unit 16's dispatch was refused: once INPROGRESS its spec is graded, and its files touched name tools/runtime/journal.py, which trips the guard of the `runtime selftest` leg unit 1 landed, absent from its §7 leg line …
- **Evidence:** TOOL-dWellOiledMachine-70's spec changed at 54b9d4cdc, past its audited revision rev-1 (089c397aa); TOOL-dWellOiledMachine-70's spec changed at 0cf1d69d7, past its audited revision rev-1 (089c397aa).
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the commit 54b9d4cdc carries, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
