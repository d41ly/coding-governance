# DEPL-dShippedRelease-3 deviation 1093 — the role of the notes review rises to a larger budget, a file the spec does not list

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [2 Scope S10, 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The notes review is a row of the loop program alone, and no role file is among the files touched.
- **After:** The budget of gov-deployer is raised to the size of its static block with that row in it, and its agent file is rendered again.
- **Cause:** builder discovery
- **Reason:** A role prints the items it acts in, so the row grows the static block of its role past the declared budget.
- **Evidence:** `tools/roles/roles_lib.py#render_static_block`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
