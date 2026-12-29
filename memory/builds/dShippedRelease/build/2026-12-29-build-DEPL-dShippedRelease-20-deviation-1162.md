# DEPL-dShippedRelease-20 deviation 1162 — the reading's local git calls no longer hold the grant

**Serves:** deviation DEPL-dShippedRelease-20

- **Departs from:** `DEPL-dShippedRelease-20@rev-4` [2 Scope S5]
- **Hand-off:** spec-to-code
- **Before:** S5 adds orders_open and names nothing else of the reading.
- **After:** load_committed_receipt gives its fetch the grant's helper, and the calls over the scratch repository run under build_step_env, which holds none. The count is a dash where orders is no list.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-76 left the grant to the git calls that ask the remote, and this reader was the one still outside that rule.
- **Evidence:** `tools/govkit/adopter_reading.py#load_committed_receipt`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-20
- **Made-by:** lease-dShippedRelease
- **Origin:** written
