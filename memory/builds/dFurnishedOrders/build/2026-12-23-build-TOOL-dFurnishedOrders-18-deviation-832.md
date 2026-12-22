# TOOL-dFurnishedOrders-18 deviation 832 — the inlined notes ride in a handed fence

**Serves:** deviation TOOL-dFurnishedOrders-18

- **Departs from:** `TOOL-dFurnishedOrders-18@rev-7` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Section 4 sends render_code_notes_slot's text to the order as it is, with no fence
- **After:** render_handoff puts the body of a filled block in one handed fence under work-order, and leaves the query lines of on-demand unfenced
- **Cause:** builder discovery
- **Reason:** A bundle's rows are file content, and a backticked blob: or record: span in one of them is graded as an anchor of the order, so the render refused; the fence keeps it ungraded, as the problems slot does
- **Evidence:** `tools/roles/handoff.py#render_handoff`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-18
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
