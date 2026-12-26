# TOOL-dIndexedDesign-6 deviation 556 — the staged half of AC6 runs without the only flag

**Serves:** deviation TOOL-dIndexedDesign-6

- **Departs from:** `TOOL-dIndexedDesign-6@rev-5` [§6 AC6]
- **Hand-off:** spec-to-code
- **Before:** AC6 runs the hygiene check with its only flag naming check 12 and reads the held line with the staged flag beside it
- **After:** the staged run is the check with the staged flag alone, which prints the held line and no agreement finding
- **Cause:** builder discovery
- **Reason:** the engine refuses the only flag beside the staged one before it reads any check
- **Evidence:** `tools/memory-tree/check-memory-hygiene.sh#check_selected`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-6
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
