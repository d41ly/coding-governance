# TOOL-dWellOiledMachine-8 deviation 1536 — TOOL-dWellOiledMachine-8's spec revised past rev-5

**Serves:** deviation TOOL-dWellOiledMachine-8

- **Departs from:** `TOOL-dWellOiledMachine-8@rev-5`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-8`'s spec as its header at rev-5 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-5, oldest first: at 02183d7c8, TOOL-dWellOiledMachine-8 rev-6 folds the write set its first pass needed.
- **Cause:** builder discovery
- **Reason:** the commit 02183d7c8 gives it, quoted in part: Unit 8's builder built the whole unit (run wf_315280e9-793) but could not commit: the build needed paths beyond the spec's estimate, and their re-dispatch was refused for a guard leg missing from §7. Rev-6 adds those paths to Files touched and the six legs they trip to §7, and records the builder's M3 fold of S3's pack class to `refuse`. The pass's work is saved as a patch for the second pass
- **Evidence:** TOOL-dWellOiledMachine-8's spec changed at 02183d7c8, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the commit 02183d7c8 carries, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
