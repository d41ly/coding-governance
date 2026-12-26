# DEPL-dShippedRelease-31 deviation 807 — the adopters kind is a header row written by hand, since a fields row cannot name a ref

**Serves:** deviation DEPL-dShippedRelease-31

- **Departs from:** `DEPL-dShippedRelease-31@rev-5` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** the `adopters` row is of form `fields`, written by `record_kinds.py new --form fields` with one `--field` per row of the data model's table
- **After:** the row is of form `header` with the same field names, written by hand beside the `adopter-register` row, and the view re-rendered with `--write`
- **Cause:** builder discovery
- **Reason:** `check_home` reds a `fields` row whose home is a ref, because that form grades tracked files; the landed ref kinds, `lifecycle-request` among them, are `header` rows, a form the factory does not write
- **Evidence:** `tools/memory-tree/record_kinds.py#check_home`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-31
- **Made-by:** lease-dShippedRelease
- **Origin:** written
