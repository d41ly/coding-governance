# TOOL-dFurnishedOrders-20 deviation 830 — the files the change needs beyond the spec's list

**Serves:** deviation TOOL-dFurnishedOrders-20

- **Departs from:** `TOOL-dFurnishedOrders-20@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The files-touched list names neither the frame order, the Skill, the symbol index nor the generated build indexes, and its line citations of the driver stand at an older base
- **After:** The pass also writes the frame order in render_agents.py, the Skill template and its render, the symbol index and the generated build indexes; the Skill's fenced list drops the word local from its --feed line so the render stays inside its size limit
- **Cause:** builder discovery
- **Reason:** Arm 25 reads the material blocks in the frame order, the kit gate reads every verb in the Skill's fenced list, and that file stood too near its limit for a new line
- **Evidence:** `tools/roles/render_agents.py#FRAME_ORDER`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-20
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
