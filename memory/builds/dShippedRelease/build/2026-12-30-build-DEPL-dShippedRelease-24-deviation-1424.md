# DEPL-dShippedRelease-24 deviation 1424 — the ordinary merge refuses the machine's managed files

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-7` [2 S5]
- **Hand-off:** spec-to-code
- **Before:** S5 names what `--install-guards` refuses, and says nothing of the merge that `apply` and `update` run over the file `GOV_SETTINGS_JSON` names.
- **After:** `run` exits 2 and writes nothing where that file lies in the platform's managed directory, or where a guard table stands at the place S4 gives it. A project file outside its tree still merges under `managed`. Where the runtime kit holds no `preflight.py` the directory is not known, and the guard table alone answers.
- **Cause:** builder discovery
- **Reason:** The closing review's H1: S3 lets the variable name the managed file, and an update with it set wrote a project's whole hook pack there.
- **Evidence:** `tools/settings-merge.py#check_managed_file`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
