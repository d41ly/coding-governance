# TOOL-dMendedShelf-3 deviation 12 — the help page for the pack keys moves with the checker's printed line, outside files touched

**Serves:** deviation TOOL-dMendedShelf-3

- **Departs from:** `TOOL-dMendedShelf-3@rev-2` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names tools/check-wiring.test.sh, tools/check-wiring.sh and the acceptance ledger, and §5 user docs moves a page only where a checker fix changes a printed line
- **After:** the pass also edits help/runtime.md, one paragraph naming the two lines check_fragments prints for a fragment its keys could not be read from
- **Cause:** builder discovery
- **Reason:** the checker fix behind BP2 AC6 and the prefix remedy arm prints a new `was not read` line where no merger runs, so the charter's docs rule moves the page that documents how the packs are read, and Files touched did not list it
- **Evidence:** tools/check-wiring.sh#check_fragments
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-3
- **Made-by:** lease-dMendedShelf
- **Origin:** written
