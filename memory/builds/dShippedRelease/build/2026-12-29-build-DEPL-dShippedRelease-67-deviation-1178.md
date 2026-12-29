# DEPL-dShippedRelease-67 deviation 1178 — the verb already selected through resolve_selection, so only the cases were left to build

**Serves:** deviation DEPL-dShippedRelease-67

- **Departs from:** `DEPL-dShippedRelease-67@rev-3` [4 Design Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names `tools/govkit/govkit.py` for S1, and the Goal reads the verb as one that would take the conditional kits.
- **After:** Only `tools/govkit/kit_walk.py` changed. Three plants and one check of `empty-repo` observe the selection that stands.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-17 was built with S1 in its own spec: `cmd_install` hands the mode and the ids to `cmd_intake` and `cmd_apply`, and both call `resolve_selection`.
- **Evidence:** `tools/govkit/govkit.py#cmd_install`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-67
- **Made-by:** lease-dShippedRelease
- **Origin:** written
