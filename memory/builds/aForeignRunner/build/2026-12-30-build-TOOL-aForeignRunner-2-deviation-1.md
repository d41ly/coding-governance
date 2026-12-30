# TOOL-aForeignRunner-2 deviation 1 — the wiring arm compares the two counts and pins no figure

**Serves:** deviation TOOL-aForeignRunner-2

- **Departs from:** `TOOL-aForeignRunner-2@rev-1` [S4]
- **Hand-off:** spec-to-code
- **Before:** S4 says each arm repeats its criterion, and AC1 prints measured 46 for both rows
- **After:** the arm in tools/check-wiring.test.sh runs the two rows of AC1 and passes where both counts are read, above 1 and equal; it types no 46
- **Cause:** builder discovery
- **Reason:** the suite ships to adopters on other bash versions, where the count differs, and the figure already lives in the ceilings file; the defect is a difference between the two homes, which equality reds at 48 against 46
- **Evidence:** tools/check-wiring.test.sh#_fcdir
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aForeignRunner under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aForeignRunner-2
- **Made-by:** lease-aForeignRunner
- **Origin:** written
