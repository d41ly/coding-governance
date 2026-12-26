# DEPL-dShippedRelease-1 deviation 834 — the kind row is edited after the factory writes it

**Serves:** deviation DEPL-dShippedRelease-1

- **Departs from:** `DEPL-dShippedRelease-1@rev-8` [2, S9]
- **Hand-off:** spec-to-code
- **Before:** The `landing` row is made through `record_kinds.py new`.
- **After:** `record_kinds.py new` appended the row, then its `id-rule`, its `form` and its `source` were set by hand to the row section 4 states.
- **Cause:** builder discovery
- **Reason:** The factory writes the forms fields, fence and generated alone and takes no id rule and no source.
- **Evidence:** `tools/memory-tree/record_kinds.py#add_record_kind`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-1
- **Made-by:** lease-dShippedRelease
- **Origin:** written
