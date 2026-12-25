# TOOL-dSteadyHold-2 deviation 8 — an off library view reads HEAD up to three times per verb, not once per render

**Serves:** deviation TOOL-dSteadyHold-2

- **Departs from:** `TOOL-dSteadyHold-2@rev-1` [5. Production-readiness checklist]
- **Hand-off:** spec-to-code
- **Before:** perf: S1 adds one git rev-parse per render, before the policy read
- **After:** check_head_born runs in each read_armed_views call, which read_library_switch and render_library_views both make, and once more to name the off line's reason
- **Cause:** builder discovery
- **Reason:** each verb reads the switch before it renders and then renders, two read_armed_views calls today, and the off line's reason is chosen after the names come back empty; one rev-parse each costs milliseconds and threading a flag through both callers adds a parameter nothing else reads
- **Evidence:** tools/memory-tree/library_views.py#render_library_views
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-2
- **Made-by:** lease-dSteadyHold
- **Origin:** written
