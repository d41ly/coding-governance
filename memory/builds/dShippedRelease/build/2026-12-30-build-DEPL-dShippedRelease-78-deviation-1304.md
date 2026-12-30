# DEPL-dShippedRelease-78 deviation 1304 — a remote is named by its flag, and a new one takes a flag of its own

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S62, 6 AC52]
- **Hand-off:** spec-to-code
- **Before:** Each refused value of `register` is named.
- **After:** The key, the name and the branch are named. The remote is named by its flag, and another remote for a key that is registered is taken under `--move-remote`.
- **Cause:** builder discovery
- **Reason:** A remote may hold what must not be printed, as the verb's own rule says.
- **Evidence:** `tools/govkit/govkit.py#check_register_values`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
