# TOOL-dFurnishedOrders-36 deviation 681 — the suite count on gov is observed from the repository root

**Serves:** deviation TOOL-dFurnishedOrders-36

- **Departs from:** `TOOL-dFurnishedOrders-36@rev-2` [acceptance]
- **Hand-off:** spec-to-code
- **Before:** AC2 runs the step from its own directory with the target `.` and expects a kit suite in the count
- **After:** AC2 is observed from the repository root, where `.` is the tree the upgrade row names; run from the step directory, the scan holds that directory alone and counts no kit suite
- **Cause:** builder discovery
- **Reason:** The target is an argument and `.` resolves against the working directory, so the criterion as written names a subdirectory; TOOL-dFurnishedOrders-41 S3 settles the same point
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#derive_call_sites`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-36
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
