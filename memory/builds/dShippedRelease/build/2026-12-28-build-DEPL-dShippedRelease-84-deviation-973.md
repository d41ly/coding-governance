# DEPL-dShippedRelease-84 deviation 973 — AC2 has a failing case of its own

**Serves:** deviation DEPL-dShippedRelease-84

- **Departs from:** `DEPL-dShippedRelease-84@rev-4` [7 New arm]
- **Hand-off:** spec-to-code
- **Before:** Both plants of AC1 and AC2 share one failing case, the read by prefix.
- **After:** With the reader answering the first line whatever it says, both plants of AC1 pass the close and go red. The plant of AC2 does not, since BLOCKED is a member either way: its failing case is the BLOCKED rule of test_verdict_borne_out cut out.
- **Cause:** builder discovery
- **Reason:** A failing case that cannot go red would be recorded as seen when it was not.
- **Evidence:** `tools/loop/deploy_items.py#test_verdict_borne_out`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-84
- **Made-by:** lease-dShippedRelease
- **Origin:** written
