# TOOL-dFurnishedOrders-31 deviation 749 — the template line names the field in words, never as establishes:list

**Serves:** deviation TOOL-dFurnishedOrders-31

- **Departs from:** `TOOL-dFurnishedOrders-31@rev-3` [acceptance]
- **Hand-off:** spec-to-code
- **Before:** AC2 reads `establishes:list` on the template line and counts `or outcome: establishes`
- **After:** The rendered line reads `establishes (a list of rows, ...)` and an arm line `Or <lead>, returning outcome: <outcome>;`, so the suite's case reads those two shapes
- **Cause:** builder discovery
- **Reason:** a role file spells each field's type in words, and the grep the spec names matches no arm line whatever the arms are, so it could not have failed
- **Evidence:** `tools/roles/roles_lib.py#ESTABLISHES_WORDS`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-31
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
