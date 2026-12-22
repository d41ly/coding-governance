# TOOL-dFurnishedOrders-25 deviation 651 — derive_call_sites returns its counts beside the paths

**Serves:** deviation TOOL-dFurnishedOrders-25

- **Departs from:** `TOOL-dFurnishedOrders-25@rev-2` [scope]
- **Hand-off:** spec-to-code
- **Before:** S1 has derive_call_sites return the population alone, and S5 prints counts of what each subtraction took without saying where they come from
- **After:** derive_call_sites returns the call sites, the tracked count and the two subtraction counts; scan_retired_args, which held the listing, now takes the call sites
- **Cause:** builder discovery
- **Reason:** The counts are known only where the subtractions run, and a second listing would be free to disagree with the first
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#derive_call_sites`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-25
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
