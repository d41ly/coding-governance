# DEPL-dShippedRelease-136 deviation 1059 — the disposal asks the BLOCKED rule of unit 84 no more, since the table rule settles it

**Serves:** deviation DEPL-dShippedRelease-136

- **Departs from:** `DEPL-dShippedRelease-136@rev-4` [2 S2, 3 second bullet]
- **Hand-off:** spec-to-code
- **Before:** The second non-goal says that S2 of DEPL-dShippedRelease-84 stands, and that S2 here refuses BLOCKED beside nothing earlier.
- **After:** The close asks the rule as before, over the count that a field states. The disposal no longer asks it: that arm could not be reached, so it is gone, and the line reads no confirmed row under BLOCKED.
- **Cause:** builder discovery
- **Reason:** A guard above a fold that leaves the fold's own test dead reads as coverage it is not.
- **Evidence:** `tools/loop/deploy_items.py#parse_confirmed_findings`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-136
- **Made-by:** lease-dShippedRelease
- **Origin:** written
