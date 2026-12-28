# DEPL-dShippedRelease-83 deviation 968 — the rule about dot-dot is seen red at the path test, since git refuses such a path by itself

**Serves:** deviation DEPL-dShippedRelease-83

- **Departs from:** `DEPL-dShippedRelease-83@rev-6` [7 New arm]
- **Hand-off:** spec-to-code
- **Before:** Section 7 gives both plants one failing case, the prefix test cut out.
- **After:** With that test cut out, the other build's report passes and AC1 goes red, but the close still refuses the AC2 path, because git finds no tree entry named dot-dot. The spellings in check_review_values ask test_report_path itself, a dot-dot path among them, and go red there. AC2 is still observed at the close.
- **Cause:** builder discovery
- **Reason:** A failing case that cannot go red would be recorded as seen when it was not.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_values`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-83
- **Made-by:** lease-dShippedRelease
- **Origin:** written
