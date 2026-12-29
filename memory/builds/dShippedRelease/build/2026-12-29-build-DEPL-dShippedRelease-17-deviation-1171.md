# DEPL-dShippedRelease-17 deviation 1171 — the four items return none, since no record kind is a receipt

**Serves:** deviation DEPL-dShippedRelease-17

- **Departs from:** `DEPL-dShippedRelease-17@rev-7` [4 Design The items]
- **Hand-off:** spec-to-code
- **Before:** returns is record-kind.receipt.
- **After:** returns is none on each of the four rows, and the witness names the receipt.
- **Cause:** builder discovery
- **Reason:** record-kinds.toml registers no kind of that name, and a receipt is one file rewritten in place, not a record.
- **Evidence:** `tools/loop/loop.toml#item.kits.update`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-17
- **Made-by:** lease-dShippedRelease
- **Origin:** written
