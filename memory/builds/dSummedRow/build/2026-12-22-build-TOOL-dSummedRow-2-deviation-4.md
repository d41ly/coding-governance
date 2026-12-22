# TOOL-dSummedRow-2 deviation 4 — the suite gained write_staged_driver and write_ledger_home helpers the inventory does not name

**Serves:** deviation TOOL-dSummedRow-2

- **Departs from:** `TOOL-dSummedRow-2@rev-1` [4. Inventory]
- **Hand-off:** spec-to-code
- **Before:** The Inventory names check_rule_table, read_reconcile_class, check_reconcile_rules and read_merge_attrs as every new name, none of them in merge-rows.test.sh
- **After:** merge-rows.test.sh group 53 also defines write_staged_driver, the cmp-guarded sed rewrite of a fixture driver copy, and write_ledger_home, the committed memory/project/zprobe.txt plant, each with a purpose comment
- **Cause:** builder discovery
- **Reason:** arm (g) stages two breaks of the real table and arms (h) and (i) plant three homes in one repo; the helpers hold the copy-guard-move and the plant once, lexicon --suggest --as sh.function answers OK for both, and code_enrich --measure still counts 34 merge-rows lines
- **Evidence:** `tools/memory-tree/merge-rows.test.sh#write_staged_driver`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSummedRow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSummedRow-2
- **Made-by:** lease-dSummedRow
- **Origin:** written
