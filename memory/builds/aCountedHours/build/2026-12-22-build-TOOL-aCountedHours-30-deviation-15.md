# TOOL-aCountedHours-30 deviation 15 — one helper renders a framing by both routes

**Serves:** deviation TOOL-aCountedHours-30

- **Departs from:** `TOOL-aCountedHours-30@rev-1` [4. Design / Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory names three new functions of tools/roles/render_agents.py
- **After:** run_frame_routes is a fourth: check_frame_cases' two-route comparison moved into it, and check_recorded_arguments calls it too
- **Cause:** builder discovery
- **Reason:** the M4 case is the second place that compares frame's task with the --framed-by render, and the charter's reuse rule asks for one helper there, not a copy
- **Evidence:** tools/roles/render_agents.py#run_frame_routes
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-30
- **Made-by:** lease-aCountedHours
- **Origin:** written
