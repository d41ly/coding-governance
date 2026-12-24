# TOOL-dFurnishedOrders-41 deviation 859 — the step also mints a suite derivation, a bounded read and three constants

**Serves:** deviation TOOL-dFurnishedOrders-41

- **Departs from:** `TOOL-dFurnishedOrders-41@rev-4` [design]
- **Hand-off:** spec-to-code
- **Before:** the Inventory names derive_tree_homes as the one function minted in the step
- **After:** the step also holds derive_withheld_suites, read_head, and the constants READ_CAP, LINK_MODES and SUITE_NAMES
- **Cause:** builder discovery
- **Reason:** S8 and S9 are one derivation derive_call_sites calls, and the kit.toml read of S6 shares the bound of S12, so no read of a target's kit.toml or call site is whole
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#derive_withheld_suites`; `tools/govkit/steps/retired_dispatch_args.py#read_head`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-41
- **Made-by:** owner
- **Origin:** written
