# DEPL-dShippedRelease-24 deviation 1202 — the act refuses a project's own settings file

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-6` [2 Scope]
- **Hand-off:** spec-to-code
- **Before:** The act writes the file `GOV_SETTINGS_JSON` names, and refuses only another command.
- **After:** It also refuses `.claude/settings.json`, and any file that holds a dispatcher entry with no managed table beside it.
- **Cause:** builder discovery
- **Reason:** The variable names a project's own settings where those sit outside the tree. The act would have taken out every entry that is no guard's, and each `onFailure`. The help page says what such a machine does.
- **Evidence:** `tools/settings-merge.py#write_managed_guards`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
