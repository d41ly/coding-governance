# TOOL-dFurnishedOrders-2 deviation 837 — the batch renders observed also pass the allowance

**Serves:** deviation TOOL-dFurnishedOrders-2

- **Departs from:** `TOOL-dFurnishedOrders-2@rev-5` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC1's command names no --allowance, and its units are spelled X-1 and X-2
- **After:** The observed commands add --allowance with one routed path and name units of the grammar <FAMILY>-<slug>-<digits>
- **Cause:** builder discovery
- **Reason:** The builder's item is of the product class, so its render refuses a work order granted no path, and the render refuses a --unit outside the id grammar
- **Evidence:** `tools/roles/adopt-roles.test.sh#build_fixture`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-2
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
