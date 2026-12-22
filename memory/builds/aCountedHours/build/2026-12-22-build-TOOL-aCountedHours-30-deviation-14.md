# TOOL-aCountedHours-30 deviation 14 — the card case hands its inputs as content

**Serves:** deviation TOOL-aCountedHours-30

- **Departs from:** `TOOL-aCountedHours-30@rev-1` [4. Design / The rows]
- **Hand-off:** spec-to-code
- **Before:** the M4 case sets ROUTED_PATHS, a product allowance class and a card:route? read, and names no value for roles.handoff-inputs
- **After:** check_recorded_arguments also binds roles.handoff-inputs to content, so card:route is cut from the card file
- **Cause:** builder discovery
- **Reason:** under reference, the default, card:route is derived from the build, unit and spec, so AC9's cut of card from print_framed_spawn left the arm green; under content it reds
- **Evidence:** tools/roles/render_agents.py#check_recorded_arguments
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-30
- **Made-by:** lease-aCountedHours
- **Origin:** written
