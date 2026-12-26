# DEPL-dShippedRelease-10 deviation 790 — update lands a file gov moved from one kit to another

**Serves:** deviation DEPL-dShippedRelease-10

- **Departs from:** `DEPL-dShippedRelease-10@rev-9` [4, Files touched and AC11]
- **Hand-off:** spec-to-code
- **Before:** the spec names no change to how `update` treats a file gov renamed between two kits.
- **After:** a destination counts as decided by the rename walk only for the kit whose receipt row held the old source, so the kit that took the file over lands it.
- **Cause:** builder discovery
- **Reason:** a target holding the unattended kit from before its hooks moved gained the runtime kit without the hook files, and the step `runtime/unattended-hooks-to-packs` refused over the missing `gate-guard.js`; the fix brief admits a repair where a probe shows the cause.
- **Evidence:** `tools/govkit/govkit.py#_cmd_update`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-10
- **Made-by:** lease-dShippedRelease
- **Origin:** written
