# TOOL-dMendedShelf-5 deviation 9 — the acceptance ledger the commit hook asks is outside the files-touched list

**Serves:** deviation TOOL-dMendedShelf-5

- **Departs from:** `TOOL-dMendedShelf-5@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists tools/govkit/steps/conf_pins_to_ledger.py and tools/govkit/govkit.py only
- **After:** the pass commit also writes memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-5-1-acceptance-ledger.md, evidencing AC1 to AC3
- **Cause:** builder discovery
- **Reason:** the pre-commit memory hygiene leg check 23 refuses a CLOSED unit whose numbered criteria no log record evidences, so the close needs a ledger the list does not name
- **Evidence:** memory/HYGIENE.md#Acceptance ledger — how a built unit evidences its criteria
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-5
- **Made-by:** lease-dMendedShelf
- **Origin:** written
