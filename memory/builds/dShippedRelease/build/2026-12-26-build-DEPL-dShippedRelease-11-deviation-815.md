# DEPL-dShippedRelease-11 deviation 815 — read_withdrawn_parents is split so one parent can be read alone

**Serves:** deviation DEPL-dShippedRelease-11

- **Departs from:** `DEPL-dShippedRelease-11@rev-4` [4, The state read; 4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the `withdrawn` row reads `read_withdrawn_parents`, and `tools/loop/loop_parents.py` is not on the Files touched list.
- **After:** `read_withdrawn_parents` is composed of four functions in the same file, `read_parent_edges`, `read_parent_run`, `read_parent_move` and `check_parent_ended`, which `tools/loop/deploy_items.py` calls; its own answers stand.
- **Cause:** builder discovery
- **Reason:** that function takes the dependent build and refuses a parent with no local folder, while `read_parent_state` takes the parent alone and answers `absent` for it, so a second copy of the test was the alternative.
- **Evidence:** `tools/loop/loop_parents.py#check_parent_ended`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-11
- **Made-by:** lease-dShippedRelease
- **Origin:** written
