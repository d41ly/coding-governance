# DEPL-dShippedRelease-20 deviation 1159 — a tree with no outbox still counts its rows, and none means nothing at all

**Serves:** deviation DEPL-dShippedRelease-20

- **Departs from:** `DEPL-dShippedRelease-20@rev-4` [4 Design The states]
- **Hand-off:** spec-to-code
- **Before:** An empty orders list prints orders: none, and a tree with no outbox prints orders: no outbox.
- **After:** Rows with no outbox print orders: no outbox and then the counts. An empty list beside a file no row names prints the counts and the file. Orders that are no list, and a row that is no table, are the MALFORMED finding.
- **Cause:** builder discovery
- **Reason:** A clone holds rows and no folder, and most installs hold files and no row. The short words alone would hide both.
- **Evidence:** `tools/run-gates/check-receipt.py#check_orders`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-20
- **Made-by:** lease-dShippedRelease
- **Origin:** written
