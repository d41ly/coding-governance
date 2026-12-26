# DEPL-dShippedRelease-10 deviation 783 — S4 writes three files and a row, not four files

**Serves:** deviation DEPL-dShippedRelease-10

- **Departs from:** `DEPL-dShippedRelease-10@rev-8` [S4 and AC4]
- **Hand-off:** spec-to-code
- **Before:** AC4 says the four files and the registry row exist; S4 names `kit.toml`, a `README.md`, a module and the `[[entry]]` row.
- **After:** the factory writes the three files S4 names and the registry row, and in a tree holding no deployer registry it writes the files and says no row was written.
- **Cause:** builder discovery
- **Reason:** S4's list is the scope and holds three files, so AC4's word counts the row as a file.
- **Evidence:** `tools/playbook/kit_factory.py#write_tool_kit`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-10
- **Made-by:** lease-dShippedRelease
- **Origin:** written
