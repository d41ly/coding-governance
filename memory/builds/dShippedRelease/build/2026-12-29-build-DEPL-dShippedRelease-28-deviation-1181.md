# DEPL-dShippedRelease-28 deviation 1181 — the owner gives a field that a role file lacks with --field

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [3]
- **Hand-off:** spec-to-code
- **Before:** A field the role file lacks is named for the owner to supply at --rule, and no flag is named for it.
- **After:** accept takes --field <name>=<value> for each, refuses a field the proposal does not lack, and refuses while one is still missing.
- **Cause:** builder discovery
- **Reason:** The roles check reds a role without them, so an accept that took the row as it stood would land a broken role.
- **Evidence:** `tools/playbook/adopt_declarations.py#derive_completed`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
