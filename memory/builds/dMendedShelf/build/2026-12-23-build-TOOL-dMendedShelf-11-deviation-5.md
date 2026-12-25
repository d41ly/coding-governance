# TOOL-dMendedShelf-11 deviation 5 — the acceptance ledger AC3 reads is a file the spec's files-touched list leaves out

**Serves:** deviation TOOL-dMendedShelf-11

- **Departs from:** `TOOL-dMendedShelf-11@rev-1` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names tools/run-gates/foreign-prefix.gov.test.sh alone, while S3 and AC3 read the 33 inherited reds out of the unit acceptance ledger
- **After:** the pass also writes memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-11-1-acceptance-ledger.md, naming each inherited red by its suite and its owner
- **Cause:** builder discovery
- **Reason:** AC3 is observed by reading the ledger, so a pass writing only the suite leaves AC3 with nothing to read
- **Evidence:** `memory/builds/dMendedShelf/spec/2026-12-23-spec-TOOL-dMendedShelf-11.md#AC3`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-11
- **Made-by:** lease-dMendedShelf
- **Origin:** written
