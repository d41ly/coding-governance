# DEPL-dShippedRelease-10 deviation 788 — the fix pass repairs a landed upgrade step and three paths Files touched does not name

**Serves:** deviation DEPL-dShippedRelease-10

- **Departs from:** `DEPL-dShippedRelease-10@rev-9` [4, Files touched and AC11]
- **Hand-off:** spec-to-code
- **Before:** AC11 owes an update that carries the claim out and exits 0, and Files touched names no upgrade step, runtime help page or runbook parity pin.
- **After:** U1 and U2 of the unattended dissolve step answer a target with no unattended kit as not applicable, with help/runtime.md, the parity pin and a selftest case moved with them; the update still exits 1, now at the step runtime/node-salt-to-secret-ref.
- **Cause:** builder discovery
- **Reason:** every landed step is pending for every target, so a step that refuses a kit the target never installed stops the update; the fix brief names this step alone and says to stop at the next cause.
- **Evidence:** `tools/govkit/steps/unattended_dissolve.py#read_kit_dirs` and `tools/govkit/steps/node_salt.py#load_scan`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-10
- **Made-by:** lease-dShippedRelease
- **Origin:** written
