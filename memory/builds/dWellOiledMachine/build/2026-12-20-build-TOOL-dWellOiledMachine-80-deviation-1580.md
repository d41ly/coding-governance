# TOOL-dWellOiledMachine-80 deviation 1580 — TOOL-dWellOiledMachine-80's spec revised past rev-1

**Serves:** deviation TOOL-dWellOiledMachine-80

- **Departs from:** `TOOL-dWellOiledMachine-80@rev-1`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-80`'s spec as its header at rev-1 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-1, oldest first: at 54b9d4cdc, every live spec touching the runtime kit names unit 1's runtime selftest leg in §7; at 35c6a4fdd, clear the dispatch spec-token reds for order 30.
- **Cause:** builder discovery
- **Reason:** the commit 54b9d4cdc gives it, quoted in part: Unit 16's dispatch was refused: once INPROGRESS its spec is graded, and its files touched name tools/runtime/journal.py, which trips the guard of the `runtime selftest` leg unit 1 landed, absent from its §7 leg line …
- **Evidence:** TOOL-dWellOiledMachine-80's spec changed at 54b9d4cdc, past its audited revision rev-1 (e446e9582); TOOL-dWellOiledMachine-80's spec changed at 35c6a4fdd, past its audited revision rev-1 (e446e9582).
- **Risk:** editorial
- **Approver:** author, the run's main loop, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
