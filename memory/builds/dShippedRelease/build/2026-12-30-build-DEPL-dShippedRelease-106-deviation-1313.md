# DEPL-dShippedRelease-106 deviation 1313 — the compose engine's reads and its values are those DEPL-dShippedRelease-77 decided

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S27, S28, S33, S34, S58, 6 AC13, AC16]
- **Hand-off:** spec-to-code
- **Before:** The file a swap wrote wins when it exists, and the engine reads eight values.
- **After:** What runs answers first, then that file, then what the daemon holds. `read_engine_values` returns nine, `project-dir` the ninth. Nothing was written here.
- **Cause:** builder discovery
- **Reason:** That unit built the read after this spec was cut, and a container replaced by hand would else be hidden by the file.
- **Evidence:** `tools/integrations/engines/compose-systemd-host.sh#read_current_digest`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
