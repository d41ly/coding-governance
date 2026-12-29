# DEPL-dShippedRelease-28 deviation 1187 — eight more files change, and the kit descriptor gains a policy key and no optional row

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Seven files are touched, and kit.toml gains an optional row for each sibling kit that the module reaches.
- **After:** Also overlay_rows.py, which composes a candidate text, adopt_instructions.py, whose ruling writer takes no source file, selftest.py of the deployer, help/install.md, help/loop.md, help/README.md, the HYGIENE template with its copy, and the symbol map. kit.toml gains policy-file.guard under policies.
- **Cause:** builder discovery
- **Reason:** Each kit the module reaches is a core one, or one the descriptor requires, so the layer check asks for no optional row. The other files hold a reader, a count or a sentence that this change made wrong.
- **Evidence:** `tools/playbook/overlay_rows.py#derive_kind_composition`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
