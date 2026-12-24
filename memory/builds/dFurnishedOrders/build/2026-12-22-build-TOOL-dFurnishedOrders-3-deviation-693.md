# TOOL-dFurnishedOrders-3 deviation 693 — only the agents verb runs the notices verb

**Serves:** deviation TOOL-dFurnishedOrders-3

- **Departs from:** `TOOL-dFurnishedOrders-3@rev-4` [S4]
- **Hand-off:** spec-to-code
- **Before:** load_agent_transcript answers the pairs of its own attachments, and load_session_calls the session's notices by call id
- **After:** load_agent_transcript's return carries the key notices as None, print_agent_lines fills it through load_notices, load_session_calls is unchanged, and after a first unread transcript no later one is read
- **Cause:** builder discovery
- **Reason:** The stop hook's return check, run-state and agent-return call the same two readers, and would each have started a process per transcript for a value they never print
- **Evidence:** `tools/roles/handoff.py#load_notices`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-3
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
