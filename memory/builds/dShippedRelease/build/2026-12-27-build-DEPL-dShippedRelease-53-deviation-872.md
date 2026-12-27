# DEPL-dShippedRelease-53 deviation 872 — a pending record is read off the setter's exit and its line, and the line keeps the patch's key

**Serves:** deviation DEPL-dShippedRelease-53

- **Departs from:** `DEPL-dShippedRelease-53@rev-5` [2, S3]
- **Hand-off:** spec-to-code
- **Before:** `run_deploy_core` reads the setter's exit 1 and prints `core — <sha8> · <verdict> · record pending`.
- **After:** `write_core_fields` answers `record pending` only on exit 1 with the `absent` line, else `not recorded`, exit 2. The `core —` line of a red keeps `patch <key>` before the tail, and `refused · twice` takes the tail and its own exit 4 too.
- **Cause:** builder discovery
- **Reason:** A loop kit that crashes under the setter exits 1 as well, and that verdict would be passed as pending. DEPL-dShippedRelease-106 S50 asks for the same test on the line.
- **Evidence:** `tools/loop/deploy_items.py#write_core_fields`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-53
- **Made-by:** lease-dShippedRelease
- **Origin:** written
