# TOOL-dFurnishedOrders-40 deviation 687 — a flat entry is no kit home at any prefix, not only at the target's root

**Serves:** deviation TOOL-dFurnishedOrders-40

- **Departs from:** `TOOL-dFurnishedOrders-40@rev-2` [non-goals]
- **Hand-off:** spec-to-code
- **Before:** S3 leaves out the target root alone, and a flat entry at another prefix keeps the prefix as its home until TOOL-dFurnishedOrders-41
- **After:** an entry whose descriptor declares the `flat` kind adds no home at any prefix; its prefix is still graded, so a refused one refuses the step
- **Cause:** builder discovery
- **Reason:** the tree TOOL-dFurnishedOrders-36 left gives a flat entry no home, so building the gap would newly hide every suite an adopter keeps under its prefix, which the goal forbids; the mapping of project-owned rows stays with TOOL-dFurnishedOrders-41
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#derive_call_sites`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-40
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
