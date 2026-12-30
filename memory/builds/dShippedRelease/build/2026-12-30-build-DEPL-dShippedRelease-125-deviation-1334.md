# DEPL-dShippedRelease-125 deviation 1334 — where a kit's own defaults are graded

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-125@rev-11` [2 S27, 6 AC17]
- **Hand-off:** spec-to-code
- **Before:** The policy check compares the rows of `POLICY_DEFAULTS` with the catalogue.
- **After:** It does, by the arm `arm_adapter_defaults`, over each module-level table of that name in the tracked Python of the tree, in an adopter's as in gov's. The one table is `tools/run-gates/check_currency.py`'s, whose self-test keeps its own compare. The integrations kit holds none, by deviations 1229 and 1290.
- **Cause:** builder discovery
- **Reason:** The self-test is held on an ordinary bar, and the policy check is not.
- **Evidence:** `tools/policy/check_policy.py#arm_adapter_defaults`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
