# TOOL-dFurnishedOrders-41 deviation 858 — the build-harness suite no longer spells the CK key AC6 copies

**Serves:** deviation TOOL-dFurnishedOrders-41

- **Departs from:** `TOOL-dFurnishedOrders-41@rev-4` [acceptance]
- **Hand-off:** spec-to-code
- **Before:** AC6 takes a copy of the build-harness suite that itself spells "checklist": "CK"
- **After:** the arm plants a suite of that name naming unattended-unit.js and spelling "checklist": "CK"; the probe appends that line to a real copy
- **Cause:** builder discovery
- **Reason:** no line of the suite holds that spelling at the pass's base; it spells the key with other values, so a plain copy still hits wherever its suite is scanned
- **Evidence:** `tools/workflows/unattended-build.test.sh#run_merged_build`; `tools/govkit/selftest.py#check_retired_args_step`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-41
- **Made-by:** owner
- **Origin:** written
