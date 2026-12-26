# DEPL-dShippedRelease-12 deviation 825 — the lander's EXIT trap writes the outcome record too

**Serves:** deviation DEPL-dShippedRelease-12

- **Departs from:** `DEPL-dShippedRelease-12@rev-6` [2, S4]
- **Hand-off:** spec-to-code
- **Before:** The two traps of the lander are unchanged.
- **After:** The EXIT trap also calls `write_landing_outcome` with the exit, before it drops the ticket; the signal trap is unchanged.
- **Cause:** builder discovery
- **Reason:** S7 asks for a record on every exit past argument parsing, and section 4 says only the EXIT trap sees every path, so S4's reader line and S7 cannot both hold as written.
- **Evidence:** `tools/push-main.sh#write_landing_outcome`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-12
- **Made-by:** lease-dShippedRelease
- **Origin:** written
