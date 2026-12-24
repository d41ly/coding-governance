# TOOL-dFurnishedOrders-15 deviation 633 — the role index lists the tester's gates as an empty list

**Serves:** deviation TOOL-dFurnishedOrders-15

- **Departs from:** `TOOL-dFurnishedOrders-15@rev-5` [acceptance]
- **Hand-off:** spec-to-code
- **Before:** AC4 observes that the tester's index entry has no gates list.
- **After:** the entry holds gates as an empty list, the form every role with no granted leg takes, and grants no leg.
- **Cause:** builder discovery
- **Reason:** the index writes the key for every role, and the hooks read it; the criterion's subject, a leg granted to the tester, is absent.
- **Evidence:** `tools/roles/render_agents.py#render_roles_index`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-15
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
