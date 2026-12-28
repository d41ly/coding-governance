# DEPL-dShippedRelease-27 deviation 1034 — the harness reads move to upgrade_steps.py, and a rollback leaves an absent file absent

**Serves:** deviation DEPL-dShippedRelease-27

- **Departs from:** `DEPL-dShippedRelease-27@rev-7` [2]
- **Hand-off:** spec-to-code
- **Before:** S8 has the two halves in `govkit.py` call `resolve_install_target` for each harness.
- **After:** Both ask `derive_settings_targets`, which calls the runtime kit's `install-target` verb through `resolve_harness_target`, split out of `resolve_skill_home` in `upgrade_steps.py`. Taking an entry out renders only the settings files that stand. An unread `runtime.harnesses` wires no hook and says why.
- **Cause:** builder discovery
- **Reason:** The deployer reaches the runtime kit as a process already, and a second copy of that read would be the first with another name. The merge creates a file that is absent, which a rollback must not.
- **Evidence:** `tools/govkit/govkit.py#derive_settings_targets`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-27
- **Made-by:** lease-dShippedRelease
- **Origin:** written
