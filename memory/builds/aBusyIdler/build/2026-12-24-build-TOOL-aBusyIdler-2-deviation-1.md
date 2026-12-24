# TOOL-aBusyIdler-2 deviation 1 — a measurement row no longer opens with another unit's id

**Serves:** deviation TOOL-aBusyIdler-2

- **Departs from:** `TOOL-aBusyIdler-2@rev-3` [4. Design, the table of child starts per reader]
- **Hand-off:** spec-revised
- **Before:** the table's second row opens with the id of the first unit of aSharedAnswer
- **After:** the same row opens with the word `with`, then the same id; every figure stays as it was
- **Cause:** design defect
- **Reason:** hygiene check 13 reads a table row that opens with an id as the place that defines it, so the row claimed a unit of another build; no design, criterion or code moves
- **Evidence:** tools/memory-tree/corpus_ids.py
- **Risk:** editorial
- **Approver:** author, the main loop of aBusyIdler
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-2
- **Made-by:** lease-aBusyIdler
- **Origin:** written
