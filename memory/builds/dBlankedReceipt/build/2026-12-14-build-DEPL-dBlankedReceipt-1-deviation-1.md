# DEPL-dBlankedReceipt-1 deviation 1 — AC1's path grep also matches the generated table rows

**Serves:** deviation DEPL-dBlankedReceipt-1

- **Departs from:** `DEPL-dBlankedReceipt-1@rev-1` [6. Acceptance criteria AC1]
- **Hand-off:** spec-to-code
- **Before:** AC1 says git grep -n -E '^path = ' over tools/memory-tree/kit.toml prints nothing once the two seed rules spell include
- **After:** the two [[files]] rules spell include and the grep still prints the five [[generated]] rows (lines 743 751 759 768 774) whose path key govkit reads and S1 forbids moving
- **Cause:** builder discovery
- **Reason:** the grep is unanchored to the [[files]] table: path is a declared key of [[generated]], so emptying it would break five generated rows and contradict S1 (no other line of the descriptor moves); the criterion the goal needs is that no [[files]] rule spells path, which holds
- **Evidence:** tools/memory-tree/kit.toml@9089ba0b:743
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-1
- **Made-by:** lease-dBlankedReceipt
