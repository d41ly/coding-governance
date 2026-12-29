# DEPL-dShippedRelease-121 deviation 1153 — the rule holds for every case, so no list of grading cases is kept

**Serves:** deviation DEPL-dShippedRelease-121

- **Departs from:** `DEPL-dShippedRelease-121@rev-4` [2 S2, 5, 6 AC2]
- **Hand-off:** spec-to-code
- **Before:** GRADING_CASES names each case whose assertion reads the check's exit, any other case keeps the caller's environment, and a case left off the list is vacuous again.
- **After:** No list. Every row of CASES is held to the rule, the grading ones the spec does not name among them, install-from and refused-clean. Four cases start a child that does hold the override: tagged-clone and refused-clean hand it to their own run, and step-modes and role-pair say so where they start theirs.
- **Cause:** builder discovery
- **Reason:** A list has to be kept as cases are added, and the spec names its own gap. A rule over all of them has none, and a case added later is graded the day it lands.
- **Evidence:** `tools/govkit/steps/receipt_schema_5.py#CASES`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-121
- **Made-by:** lease-dShippedRelease
- **Origin:** written
