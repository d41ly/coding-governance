# TOOL-dIndexedDesign-3 deviation 653 — the driver suite arm covers the plan half of AC9 too

**Serves:** deviation TOOL-dIndexedDesign-3

- **Departs from:** `TOOL-dIndexedDesign-3@rev-8` [§7 Gates]
- **Hand-off:** spec-to-code
- **Before:** the New arm line of the driver suite covers AC1 to AC4, and the breakpoint plant alone covers AC9
- **After:** the driver suite arm covers AC1 to AC4 and the --plan half of AC9; the breakpoint plant covers the other half
- **Cause:** builder discovery
- **Reason:** the arm reads the pinned revision through --plan, which is the second reader AC9 is about
- **Evidence:** `tools/unattended/unattended.test.sh#FLOOR_ASSERTIONS`
- **Risk:** editorial
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-3
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
