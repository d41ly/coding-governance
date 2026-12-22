# TOOL-dFurnishedOrders-35 deviation 678 — a kit.toml at the target's own root homes nothing, and the homes are read from the tracked list

**Serves:** deviation TOOL-dFurnishedOrders-35

- **Departs from:** `TOOL-dFurnishedOrders-35@rev-2` [scope]
- **Hand-off:** spec-to-code
- **Before:** S2 subtracts every tracked path under a directory holding a `kit.toml`, and section 5 prices one glob for it
- **After:** The homes are the directories of the tracked `kit.toml` files, and one at the root of the target adds no home
- **Cause:** builder discovery
- **Reason:** A root `kit.toml` would empty the scan and pass every target unread; the tracked list is already in hand, and TOOL-dFurnishedOrders-41 S6 states the same root rule
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#derive_call_sites`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-35
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
