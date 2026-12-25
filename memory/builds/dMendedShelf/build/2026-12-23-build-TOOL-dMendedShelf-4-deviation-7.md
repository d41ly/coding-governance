# TOOL-dMendedShelf-4 deviation 7 — the acceptance ledger AC2 reads is a file the spec's files-touched list leaves out

**Serves:** deviation TOOL-dMendedShelf-4

- **Departs from:** `TOOL-dMendedShelf-4@rev-1` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names tools/govkit/selftest.py and tools/govkit/govkit.py, while S2 and AC2 read the owed suite run and its reds out of the unit acceptance ledger
- **After:** the pass also writes memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-4-1-acceptance-ledger.md, naming govkit selftest owed and the full run not observed
- **Cause:** builder discovery
- **Reason:** AC2 is observed by reading the ledger, so a pass writing only the suite leaves AC2 with nothing to read
- **Evidence:** `memory/builds/dMendedShelf/spec/2026-12-23-spec-TOOL-dMendedShelf-4.md#AC2`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-4
- **Made-by:** lease-dMendedShelf
- **Origin:** written
