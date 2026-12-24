# TOOL-dFurnishedOrders-19 deviation 700 — the builder's role file reads the rows key

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [acceptance]
- **Hand-off:** spec-to-code
- **Before:** Criterion 8 renders gov-builder with a rows file, and the files list names no role file
- **After:** `gov-builder.agent.md` reads `field.upstream.rows?`, and its agent file and its row in the kit's README follow
- **Cause:** builder discovery
- **Reason:** The renderer refuses a rows file for a role that does not read the key, and no shipped role read it, so the criterion could not run
- **Evidence:** `tools/roles/handoff.py#render_handoff`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
