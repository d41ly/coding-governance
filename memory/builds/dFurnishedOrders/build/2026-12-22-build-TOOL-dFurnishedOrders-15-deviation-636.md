# TOOL-dFurnishedOrders-15 deviation 636 — an arm's free fields are held to one line, and two arms may not share an outcome

**Serves:** deviation TOOL-dFurnishedOrders-15

- **Departs from:** `TOOL-dFurnishedOrders-15@rev-5` [scope]
- **Hand-off:** spec-to-code
- **Before:** S2 refuses a probe return for an empty subject or question or a kind outside kinds, and S1 refuses a table with no lead.
- **After:** a probe's subject or question holding a line break or the record separator is refused too, as the refusal's fields are, and derive_return_arms refuses two tables with one outcome.
- **Cause:** builder discovery
- **Reason:** the refusal's and the probe's fields are graded by one check, a subject with a line break is refused later by probe.py, and a shared outcome would leave one of the two arms unread.
- **Evidence:** `tools/roles/roles_lib.py#check_return_arm`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-15
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
