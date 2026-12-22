# TOOL-dFurnishedOrders-18 deviation 836 — the scratch render of AC3 also passes the allowance and the spec

**Serves:** deviation TOOL-dFurnishedOrders-18

- **Departs from:** `TOOL-dFurnishedOrders-18@rev-7` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC3's command names the role, the build, the unit and the item alone
- **After:** The observed command adds --allowance with one routed path and --input spec= with a fixture spec
- **Cause:** builder discovery
- **Reason:** The builder's item is of the product class and reads its spec, so the render refuses without either before any block is composed
- **Evidence:** `tools/roles/adopt-roles.test.sh#build_fixture`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-18
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
