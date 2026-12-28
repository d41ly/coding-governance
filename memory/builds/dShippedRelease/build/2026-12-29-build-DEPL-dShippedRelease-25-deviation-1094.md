# DEPL-dShippedRelease-25 deviation 1094 — the pass opens with the ask DEPL-dShippedRelease-166, since no read of gov's steps answered while it stood

**Serves:** deviation DEPL-dShippedRelease-25

- **Departs from:** `DEPL-dShippedRelease-25@rev-7` [2 Scope S8]
- **Hand-off:** spec-to-code
- **Before:** The spec adds one row to steps.toml and says nothing of the reader that refuses the file whole.
- **After:** An entry marked installable = false claims no step id. Its steps stay in steps.toml with no entry and every target owes them. A step row in its descriptor, a needs-kit naming it and a kit retired to it are each refused by name.
- **Cause:** builder discovery
- **Reason:** `read_steps` refused every row named after govkit or lib once those two joined the registry, so the row S8 adds could never be walked. The brief puts the ask first.
- **Evidence:** `tools/govkit/upgrade_steps.py#read_steps`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-25
- **Made-by:** lease-dShippedRelease
- **Origin:** written
