# TOOL-dFurnishedOrders-39 deviation 857 — the landed bounded walk of arm 74 names run_bounded

**Serves:** deviation TOOL-dFurnishedOrders-39

- **Departs from:** `TOOL-dFurnishedOrders-39@rev-5` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** Section 7 names the new arms alone, and no landed arm moves
- **After:** The bounded case of arm 74, which reds a subprocess call of the kit with no timeout keyword, also admits run_bounded, whose Popen takes none and whose wait holds the bound
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-37 AC8 landed that walk over subprocess.Popen too, so the block S3 inlines would turn it red
- **Evidence:** `tools/roles/adopt-roles.test.sh#check_arm`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-39
- **Made-by:** owner
- **Origin:** written
