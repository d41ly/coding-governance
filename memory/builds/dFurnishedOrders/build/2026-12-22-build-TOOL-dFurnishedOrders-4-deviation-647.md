# TOOL-dFurnishedOrders-4 deviation 647 — the method's size bound needed trims in the paragraphs it edits

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S6 edits the path-set context, the per-pass paragraph and the closing sentence, and AC7 bounds the file's size
- **After:** A few clauses of the same M5, M6 and M8 paragraphs are shortened with no rule changed, so AC7's bound holds
- **Cause:** builder discovery
- **Reason:** The method grew after the spec was measured, and those edits alone left it over AC7's bound
- **Evidence:** `doc.build-method#m6-passes-commits-parallelism`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
