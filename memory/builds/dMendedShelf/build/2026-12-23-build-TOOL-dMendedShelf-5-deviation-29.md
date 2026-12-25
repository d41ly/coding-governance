# TOOL-dMendedShelf-5 deviation 29 — AC1 and AC2 read the successor step id, which the walk runs after every landed row

**Serves:** deviation TOOL-dMendedShelf-5

- **Departs from:** `TOOL-dMendedShelf-5@rev-2` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC1 says the walk up case passes memory-tree/row-duplicate-pin-to-ledger with exit 0 for that step
- **After:** that id is retired; the walk passes memory-tree/row-duplicate-pin-to-ledger-2, with record-unbound-pin-to-ledger-2 and dossier-decisions-empty-pin-to-ledger-2, ordered as unlanded rows after every landed row
- **Cause:** builder discovery
- **Reason:** a retired id leaves the live rows read_steps orders, so the step AC1 observes is its successor, at the order position a new row takes
- **Evidence:** tools/govkit/registry.toml#memory-tree/row-duplicate-pin-to-ledger
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-5
- **Made-by:** lease-dMendedShelf
- **Origin:** written
