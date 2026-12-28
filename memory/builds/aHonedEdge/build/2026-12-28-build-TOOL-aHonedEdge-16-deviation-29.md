# TOOL-aHonedEdge-16 deviation 29 — the direct call with no order stands in check_rules

**Serves:** deviation TOOL-aHonedEdge-16

- **Departs from:** `TOOL-aHonedEdge-16@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the table of the self-test and AC4 name check_places as the arm whose direct call of measure_range names no order
- **After:** the expectation on the default order stands in check_rules, which holds that call, and check_rules was run beside the arms AC4 names
- **Cause:** builder discovery
- **Reason:** check_places holds no call of measure_range
- **Evidence:** tools/improve/selftest.py#check_rules
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-16
- **Made-by:** owner
- **Origin:** written
