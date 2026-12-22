# TOOL-dFurnishedOrders-11 deviation 805 — a follow-up pass sets the render selftest's pinned frame order

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names no file under the roles kit that pins the headings of a builder's order, and record 795 left that pin red
- **After:** Files touched also names `tools/roles/render_agents.py`, whose FRAME_ORDER holds the memory, code-notes and legacy headings after the inputs heading
- **Cause:** builder discovery
- **Reason:** The first pass could not declare the generator beside the agent files it renders, so a second dispatch declared that file alone
- **Evidence:** `tools/roles/render_agents.py#FRAME_ORDER`
- **Risk:** additive
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
