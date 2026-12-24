# TOOL-dSummedRow-1 deviation 2 — the suite gained a read_ledger_audit helper the inventory does not name

**Serves:** deviation TOOL-dSummedRow-1

- **Departs from:** `TOOL-dSummedRow-1@rev-1` [4. Inventory]
- **Hand-off:** spec-to-code
- **Before:** The Inventory names RECONCILE_RULES, resolve_ledger_row, read_row_count, ledger_rule and the three rule words as every new name, none of them in merge-rows.test.sh
- **After:** merge-rows.test.sh also defines read_ledger_audit, which merges the three fixture files into a copy of %A and prints the last merge-rows: stderr line, so arms 1l and 1n read the audit line and the run that follows merges the same inputs
- **Cause:** builder discovery
- **Reason:** eight arm cases read the audit line, and the copy-run-restore idiom of arm 1l repeated eight times; the helper carries a purpose comment, so the pending-purpose population of S10 stays at 34, and lexicon --suggest --as sh.function answers OK
- **Evidence:** `tools/memory-tree/merge-rows.test.sh#read_ledger_audit`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSummedRow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSummedRow-1
- **Made-by:** lease-dSummedRow
- **Origin:** written
