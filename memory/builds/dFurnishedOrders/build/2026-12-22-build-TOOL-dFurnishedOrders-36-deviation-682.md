# TOOL-dFurnishedOrders-36 deviation 682 — a receipt row at the target's root makes no kit home

**Serves:** deviation TOOL-dFurnishedOrders-36

- **Departs from:** `TOOL-dFurnishedOrders-36@rev-2` [scope]
- **Hand-off:** spec-to-code
- **Before:** S1 makes the directory of each receipt row whose source is a kit's file a kit home, the root of the target included
- **After:** A row landed at the root of the target adds no home, and neither does a root `kit.toml`; every other row's directory is one, as S1 says
- **Cause:** builder discovery
- **Reason:** A merged or seed row lands at the root, and a root home would hide every suite the adopter wrote, which the non-goals say the walk scans; TOOL-dFurnishedOrders-40 S3 states the same root rule and narrows the other rows
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#derive_call_sites`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-36
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
