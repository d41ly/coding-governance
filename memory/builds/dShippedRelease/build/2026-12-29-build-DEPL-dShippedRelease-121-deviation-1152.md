# DEPL-dShippedRelease-121 deviation 1152 — the override leaves a case's environment at one line of its world, and no derive_case_env is built

**Serves:** deviation DEPL-dShippedRelease-121

- **Departs from:** `DEPL-dShippedRelease-121@rev-4` [1, 2 S1, 2 S4, 4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** A new function, derive_case_env, answers the environment of each case's child, the override taken out for a grading case alone.
- **After:** The line DEPL-dShippedRelease-61 landed in CaseWorld.__init__ is that place, for every case, and this pass leaves it as it was. A case that means its child to hold the override says it to its own run. The case source-update already failed on the words of the check too, since DEPL-dShippedRelease-101.
- **Cause:** builder discovery
- **Reason:** The spec was grounded before its parents were built. A second environment beside the world's would be a second answer to one question, and every case starts its children from the first.
- **Evidence:** `tools/govkit/steps/receipt_schema_5.py#CaseWorld`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-121
- **Made-by:** lease-dShippedRelease
- **Origin:** written
