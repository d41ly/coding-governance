# TOOL-dFurnishedOrders-18 deviation 833 — a folded group's line is a row of the notes too

**Serves:** deviation TOOL-dFurnishedOrders-18

- **Departs from:** `TOOL-dFurnishedOrders-18@rev-7` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 reads each printed row as a path and span line with its content lines, and names only the section and count lines as no entry
- **After:** The line a bundle prints for a folded group, its directory, its row count and the --under flag that opens it, is an entry as well
- **Cause:** builder discovery
- **Reason:** The bundle counts it among its printed rows, and leaving it out would hide the rows it stands for from the block and from its cut line
- **Evidence:** `tools/playbook/tag_bundle.py#derive_folds`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-18
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
