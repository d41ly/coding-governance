# TOOL-dFurnishedOrders-5 deviation 623 — the intent lens's brief is a second carrier of the commit-message read

**Serves:** deviation TOOL-dFurnishedOrders-5

- **Departs from:** `TOOL-dFurnishedOrders-5@rev-5` [design]
- **Hand-off:** spec-to-code
- **Before:** section 4 names renderIntent's commit-message read the one carrier of the author's reasoning, and S5 withholds that one.
- **After:** the intent lens's brief in lenses.toml, which gave the same order, now reads what the INTENT block names, so renderIntent is the one carrier under either value, and REVIEW_SHAPE moves to r5.
- **Cause:** builder discovery
- **Reason:** with the brief unchanged the intent finder's cold prompt still holds the order, so AC6 could not pass.
- **Evidence:** `tools/workflows/tier2-review.template.js#renderIntent` and the `intent` row of `tools/workflows/lenses.toml`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-5
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
