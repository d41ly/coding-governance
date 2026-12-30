# DEPL-dShippedRelease-24 deviation 1427 — files beyond the spec's list, and a schema path that leaves the tree

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-7` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The list names neither the playbook kit nor `help/overlay-rows.md`, and a kind whose schema file is absent composes no row.
- **After:** `tools/playbook/overlay_rows.py` refuses, by name and before it opens a file, a `schema` value of the kinds register that leaves the tree, whether a file stands there or not. `tools/playbook/render_playbook.py` holds the arm and `help/overlay-rows.md` says it. `tools/runtime/dispatch.test.sh` is not touched, since the dispatcher's arm sits in `tools/settings-merge.py`, which a leg runs.
- **Cause:** builder discovery
- **Reason:** The brief of this fix pass gives this unit the finding, and it reproduced over a scratch tree: a value of a file outside the tree was quoted in the report's refusal.
- **Evidence:** `tools/playbook/overlay_rows.py#check_schema_path`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
