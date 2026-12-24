# TOOL-dFurnishedOrders-35 deviation 677 — the population the design pins has moved, and a second govkit file spells the command

**Serves:** deviation TOOL-dFurnishedOrders-35

- **Departs from:** `TOOL-dFurnishedOrders-35@rev-2` [design]
- **Hand-off:** spec-to-code
- **Before:** The design pins the counts of tracked files outside the records, and AC2 calls the self-test of govkit the one file outside a kit home that spells the per-pass command
- **After:** The counts are read at observation time and none is written; the step program spells the command too, and the kit-source rule takes both
- **Cause:** builder discovery
- **Reason:** The tree grew after the spec base, and the docstring of the step names the command it looks for
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#PASS_COMMAND`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-35
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
