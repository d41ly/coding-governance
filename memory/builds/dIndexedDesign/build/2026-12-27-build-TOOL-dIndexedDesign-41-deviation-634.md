# TOOL-dIndexedDesign-41 deviation 634 — the pass writes two repairs of the unit before it, and no line of the driver or its suite

**Serves:** deviation TOOL-dIndexedDesign-41

- **Departs from:** `TOOL-dIndexedDesign-41@rev-4` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the driver, its suite and the build records, and no other file
- **After:** the pass writes the hygiene suite, where one variable takes its backtick from an escape, and the shell-line ledger, where the row of the driver is lowered to its measured count; the driver and its suite are unchanged, since S1 to S3 landed in the passes the Rollout names
- **Cause:** builder discovery
- **Reason:** the build brief hands this pass both repairs of TOOL-dIndexedDesign-38: the shell-hygiene scan read the literal backtick as a command substitution feeding a loop, and a shell file under its row fails the ledger leg
- **Evidence:** `tools/memory-tree/check-memory-hygiene.test.sh#check_dcp`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-41
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
