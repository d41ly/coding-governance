# TOOL-dQuickFold-5 deviation 5 — a key case whose reason opens on a field matches its first literal

**Serves:** deviation TOOL-dQuickFold-5

- **Departs from:** `TOOL-dQuickFold-5@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** each FOLD_REFUSALS key case asserts the key's reason text up to its first field
- **After:** each key case asserts the reason's first literal segment holding a non-blank character, which is the text up to the first field for every key but spec-count
- **Cause:** builder discovery
- **Reason:** the spec-count reason opens on its count field, so its text up to the first field is empty and a needle of it matches every output, a vacuous assertion
- **Evidence:** tools/memory-tree/build_records.py#check_fold_plant
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dQuickFold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dQuickFold-5
- **Made-by:** lease-dQuickFold
