# TOOL-dSummedRow-1 deviation 1 — a summed drain needed reconcile's take to settle a key both sides carry

**Serves:** deviation TOOL-dSummedRow-1

- **Departs from:** `TOOL-dSummedRow-1@rev-1` [4. The postconditions]
- **Hand-off:** spec-to-code
- **Before:** A sum of zero writes no row and passes no_row_loss, and none of the four postconditions changes, so §4 names no change outside resolve_rows, resolve_ledger_row, read_row_count, merge and the audit line
- **After:** reconcile's take() now returns no line for a key both %A and %B carry that the row plane resolved to none, instead of reading it as a row one side moved and the other deleted and writing a conflict
- **Cause:** builder discovery
- **Reason:** AC2's 5 to 2 and to 3 fixture merged to a conflict at rc 1: the key's token survives in all three skeletons, and take() treats an empty resolution outside a region as moved-against-deleted (TOOL-aMendedLedger-9); only a reconcile rule resolves a key both sides carry to none, so the arm is exact
- **Evidence:** `tools/memory-tree/merge-rows.py#reconcile`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSummedRow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSummedRow-1
- **Made-by:** lease-dSummedRow
- **Origin:** written
