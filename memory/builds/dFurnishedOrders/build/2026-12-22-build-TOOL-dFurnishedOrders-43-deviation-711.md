# TOOL-dFurnishedOrders-43 deviation 711 — the formula of unit 40 was built and is replaced, with the fixtures that agreed with it

**Serves:** deviation TOOL-dFurnishedOrders-43

- **Departs from:** `TOOL-dFurnishedOrders-43@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S3 says the home formula of unit 40 is not built
- **After:** the formula landed with TOOL-dFurnishedOrders-40; `derive_receipt_homes` replaces it in `derive_call_sites`, and the review-harness fixtures of the arm for units 36 and 40 move to the directory `apply` lands that kit in
- **Cause:** builder discovery
- **Reason:** unit 40 built its S1 one step before this unit, and its fixtures sit at the layout of gov, which is no home on a target
- **Evidence:** `tools/govkit/selftest.py#check_retired_args_step`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-43
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
