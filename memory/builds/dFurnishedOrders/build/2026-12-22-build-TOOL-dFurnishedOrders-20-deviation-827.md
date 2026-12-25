# TOOL-dFurnishedOrders-20 deviation 827 — the problem rows ride in a handed fence

**Serves:** deviation TOOL-dFurnishedOrders-20

- **Departs from:** `TOOL-dFurnishedOrders-20@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Section 4 draws the rows of the block as plain list lines under the state line
- **After:** The rows sit in one handed fence, as the map slot's content does, and the reader of the ids takes the block with its fence
- **Cause:** builder discovery
- **Reason:** A row's text is another session's words, so an anchor-like span in it would refuse the whole render at the anchor check and a heading in it could close the block
- **Evidence:** `tools/roles/handoff.py#read_order_problems`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-20
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
