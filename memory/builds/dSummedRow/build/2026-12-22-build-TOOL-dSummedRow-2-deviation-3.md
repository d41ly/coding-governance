# TOOL-dSummedRow-2 deviation 3 — check_reconcile_rules takes an optional attrs keyword so cmd_check reads check-attr once

**Serves:** deviation TOOL-dSummedRow-2

- **Departs from:** `TOOL-dSummedRow-2@rev-1` [4. The two grades]
- **Hand-off:** spec-to-code
- **Before:** check_reconcile_rules(root, tracked, rules) takes the paths read_merge_attrs(root, tracked) answers rows for, while cmd_check calls read_merge_attrs once over every tracked path and section 5 prices one check-attr call
- **After:** check_reconcile_rules(root, tracked, rules, *, attrs=None) reads read_merge_attrs itself only when attrs is absent; cmd_check passes the map it already read, so the leg makes one check-attr call and the three-argument probe form of AC3 still holds
- **Cause:** builder discovery
- **Reason:** the three-argument signature would make cmd_check read check-attr twice over every tracked path, against section 4 and section 5 saying one read; a keyword-only default keeps the spec signature callable as written
- **Evidence:** `tools/memory-tree/merge-rows.py#check_reconcile_rules`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSummedRow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSummedRow-2
- **Made-by:** lease-dSummedRow
- **Origin:** written
