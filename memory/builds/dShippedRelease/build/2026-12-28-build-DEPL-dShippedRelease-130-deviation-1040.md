# DEPL-dShippedRelease-130 deviation 1040 — the verb has a usage row, its lines of the help page and its place in the loop kit's README

**Serves:** deviation DEPL-dShippedRelease-130

- **Departs from:** `DEPL-dShippedRelease-130@rev-4` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the module and its fixture, and section 5 says that no user document is owed.
- **After:** The usage table of the govkit kit holds a row of the verb, whose fingerprint the help page anchors, and the help page and the loop kit's README state what it writes and what it refuses.
- **Cause:** builder discovery
- **Reason:** A person runs this verb, and a command that a help page states is graded against that table. No open unit holds any of the three.
- **Evidence:** `tools/govkit/usage.toml#dispose-with-reason`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-130
- **Made-by:** lease-dShippedRelease
- **Origin:** written
