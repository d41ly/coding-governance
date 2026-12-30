# DEPL-dShippedRelease-144 deviation 1358 — the walks over the module leave no function out

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-6` [2 S6 and 6 AC3]
- **Hand-off:** spec-to-code
- **Before:** Each walk leaves `run_selftest` out by name.
- **After:** No walk leaves a function out. The label is one constant, one function reads it, and each plant is made at run time from the text the walk found, so the selftest spells neither.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED by DEPL-dShippedRelease-130, deviation 1037: an exclusion nobody needs is a place for a second parser to stand.
- **Evidence:** `tools/loop/deploy_items.py#check_opening_sites`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
