# TOOL-dFurnishedOrders-35 deviation 674 — gov's own walk is observed from the repository root

**Serves:** deviation TOOL-dFurnishedOrders-35

- **Departs from:** `TOOL-dFurnishedOrders-35@rev-2` [acceptance]
- **Hand-off:** spec-to-code
- **Before:** AC2 runs the step from its own directory with the target `.` and expects the rule `kit source tools/`
- **After:** AC2 is observed from the repository root, where `.` is the tree the upgrade row names; run from the step directory, `.` reads as that directory and the witness exits 1 under `kit.toml homes`
- **Cause:** builder discovery
- **Reason:** The target is an argument and `.` resolves against the working directory, so the criterion as written names a subdirectory; TOOL-dFurnishedOrders-41 S1 and S2 settle the same point
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#derive_call_sites`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-35
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
