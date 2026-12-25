# TOOL-dFurnishedOrders-19 deviation 702 — the fixtures that plant a return or a frame carry the new field and block

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** The files list names the adopter suite for its new arm alone and does not name the renderer's own self-test
- **After:** Arms 22, 24 and 25 of the renderer's self-test and arms 23 and 58 of the adopter suite plant returns, rows, a frame order or a field table in the new grammar
- **Cause:** builder discovery
- **Reason:** Each of those plants would fail on the absent field, on a rows line of the old spelling or on the new block, and not on what its arm observes
- **Evidence:** `tools/roles/render_agents.py#FRAME_ORDER`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
