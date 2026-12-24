# TOOL-dFurnishedOrders-17 deviation 817 — one budget key is read at two sizes of k

**Serves:** deviation TOOL-dFurnishedOrders-17

- **Departs from:** `TOOL-dFurnishedOrders-17@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 and AC5 read memory.code-budget at 1,024 bytes a k and name no other reader of the key
- **After:** The code slot reads it at 1,024 as AC5 requires, and the kit's README and help/roles.md say the landed load-set check reads the same key at 1,000 for the text --input code= hands
- **Cause:** builder discovery
- **Reason:** load_sets.py landed at 1,000 before this unit; changing it is outside this unit's files and the two measure different blocks
- **Evidence:** `tools/playbook/load_sets.py#CODE_KEY`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-17
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
