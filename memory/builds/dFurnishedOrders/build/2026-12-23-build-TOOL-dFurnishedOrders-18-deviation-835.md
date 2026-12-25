# TOOL-dFurnishedOrders-18 deviation 835 — the features are an argument of the render, passed on to a framed work order

**Serves:** deviation TOOL-dFurnishedOrders-18

- **Departs from:** `TOOL-dFurnishedOrders-18@rev-7` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S3 says render_handoff passes features=() and names no other renderer
- **After:** features is a keyword of render_handoff defaulting to the empty tuple, and render_for_work_order takes it and hands it to the destination's own render
- **Cause:** builder discovery
- **Reason:** The later reader fills the argument at one call, and a work order framed by the prompt writer would else read not-installed for features its order carries
- **Evidence:** `tools/roles/handoff.py#render_for_work_order`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-18
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
