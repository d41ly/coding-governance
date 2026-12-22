# TOOL-dFurnishedOrders-13 deviation 672 — two landed suite arms read the append's new line and lookup

**Serves:** deviation TOOL-dFurnishedOrders-13

- **Departs from:** `TOOL-dFurnishedOrders-13@rev-3` [files touched]
- **Hand-off:** spec-to-code
- **Before:** The suite gains one arm
- **After:** The arm comparing startup lines across an append reads past the added cell, and the arm counting tracked-file lookups leaves out the renderer's
- **Cause:** builder discovery
- **Reason:** Both arms pin what an append adds, and this unit adds a startup line and one lookup
- **Evidence:** `skills/session-kickoff/manifest-check.test.sh`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-13
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
