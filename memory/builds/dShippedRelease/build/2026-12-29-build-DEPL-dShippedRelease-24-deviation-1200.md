# DEPL-dShippedRelease-24 deviation 1200 — the settings target is answered with the key's value beside it

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-6` [2 Scope]
- **Hand-off:** spec-to-code
- **Before:** `derive_settings_target(root)` returns the file the guards install into.
- **After:** `derive_settings_target(why)` returns the value of `install.guards` and that file, and appends the reason a read fell back to the list it is handed.
- **Cause:** builder discovery
- **Reason:** Two of the three verbs act on the value, and one read answers both. The root is the cwd, as every other reader in that script has it.
- **Evidence:** `tools/settings-merge.py#derive_settings_target`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
