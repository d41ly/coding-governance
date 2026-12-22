# TOOL-dFurnishedOrders-13 deviation 668 — a list-marked cell head counts as a cell

**Serves:** deviation TOOL-dFurnishedOrders-13

- **Departs from:** `TOOL-dFurnishedOrders-13@rev-3` [S4]
- **Hand-off:** spec-to-code
- **Before:** A body with no cell, two cells or a head off the grammar is refused
- **After:** A head written behind a list marker counts as a cell, so it is refused as off the grammar, or as an invented map where none is installed
- **Cause:** builder discovery
- **Reason:** The charter's micro-format habit writes such lines as list items, and one read as prose would land an unchecked map in the card's tail
- **Evidence:** `skills/session-kickoff/manifest-check.sh#check_card_map`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-13
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
