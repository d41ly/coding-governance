# DEPL-dShippedRelease-145 deviation 1286 — three files beyond the list are changed, for two reds that DEPL-dShippedRelease-9 left

**Serves:** deviation DEPL-dShippedRelease-145

- **Departs from:** `DEPL-dShippedRelease-145@rev-4` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The files are `tools/govkit/matrix.py` and `tools/govkit/govkit.py`.
- **After:** Written as well are `tools/playbook/render_playbook.py`, where the columns of the runbook table and the keys they read are two tuples, `tools/memory-tree/marker-words.toml`, which has a row for `runbook-order`, and `tools/playbook/instruction_units.py`, whose fixture joins its planted word at run time. The runbook keeps every byte.
- **Cause:** builder discovery
- **Reason:** The brief of this pass asks for both repairs. `selfcheck` read the one tuple as a sentence on `update` that leaves out `GOVKIT_RERENDER`, and the `markers` arm of `annotations.py` found two words with no row.
- **Evidence:** tools/playbook/render_playbook.py#RUNBOOK_KEYS
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-145
- **Made-by:** lease-dShippedRelease
- **Origin:** written
