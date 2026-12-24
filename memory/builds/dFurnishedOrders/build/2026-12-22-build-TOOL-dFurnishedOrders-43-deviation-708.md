# TOOL-dFurnishedOrders-43 deviation 708 — a flat entry's prefix is graded before the entry is left out

**Serves:** deviation TOOL-dFurnishedOrders-43

- **Departs from:** `TOOL-dFurnishedOrders-43@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** the sketch of the home set leaves a flat entry out before it asks `target_context` for the entry
- **After:** `derive_receipt_homes` asks `target_context` first and leaves a flat entry out after it
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-40 S4 and AC2 refuse a flat entry whose prefix the engine refuses, and the order of the sketch would scan past it
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#derive_receipt_homes`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-43
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
