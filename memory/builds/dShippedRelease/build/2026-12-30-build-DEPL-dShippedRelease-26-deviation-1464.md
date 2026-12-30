# DEPL-dShippedRelease-26 deviation 1464 — one pin covers every declared workflow

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-26@rev-9` [4 Reading `ci`]
- **Hand-off:** spec-to-code
- **Before:** The reader is handed the emitted workflow in its row and no function changes for that, so the pin is derived over that one file, and over the other one for the remote-ci backend.
- **After:** `read_scope_paths` names each declared workflow the commit holds, the `remote-ci` row's and the emitted one, so the platforms, the backend and the verb `pin` derive one id. A change to either file holds both back.
- **Cause:** builder discovery
- **Reason:** The key holds one id, and the two readers needed two. The closing review, area C, M1, asks that the pin cover each workflow it is read for.
- **Evidence:** `tools/run-gates/remote_verdict.py#read_scope_paths`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
