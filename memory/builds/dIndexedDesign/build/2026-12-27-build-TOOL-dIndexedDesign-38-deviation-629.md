# TOOL-dIndexedDesign-38 deviation 629 — a policy file that does not read refuses the move into BUILDING at an earlier check

**Serves:** deviation TOOL-dIndexedDesign-38

- **Departs from:** `TOOL-dIndexedDesign-38@rev-8` [§2 S22, §6 AC16, §7]
- **Hand-off:** spec-to-code
- **Before:** both verbs refuse naming the exit of the coverage read, over an invalid policy file and with no policy kit
- **After:** both do in an install with no loop kit, which the arm builds; with the loop kit the move is refused first by check 82, which cannot read autonomy, and the dispatch names the exit as written
- **Cause:** builder discovery
- **Reason:** the move crosses a step exit, and the loop kit reads the same policy file for the owner gate there before the Design exit is read; either way the move is refused and the phase stands
- **Evidence:** tools/unattended/unattended.sh#check_phase_gates
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-38
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
