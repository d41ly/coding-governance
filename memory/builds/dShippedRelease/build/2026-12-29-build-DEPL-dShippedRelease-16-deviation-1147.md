# DEPL-dShippedRelease-16 deviation 1147 — a program in the root of the adopter's tree is not started, and a link of it leads nowhere

**Serves:** deviation DEPL-dShippedRelease-16

- **Departs from:** `DEPL-dShippedRelease-16@rev-4` [2 Scope S1]
- **Hand-off:** spec-to-code
- **Before:** The isolation is GIT_CONFIG_NOSYSTEM, GIT_CONFIG_GLOBAL, an empty core.hooksPath and an empty credential.helper.
- **After:** build_step_env also sets NoDefaultCurrentDirectoryInExePath and check_offer_env asks for it. The offer's environments also set core.symlinks to false and core.longpaths to true.
- **Cause:** builder discovery
- **Reason:** Seen on Windows: with that variable unset a git.exe in the root of the target ran in place of git when the policy reader stood there. A symbolic link of the tree would else take a write out of the clone.
- **Evidence:** `tools/govkit/upgrade_steps.py#build_step_env`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-16
- **Made-by:** lease-dShippedRelease
- **Origin:** written
