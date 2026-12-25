# TOOL-dFurnishedOrders-32 deviation 793 — the files list lacks the schema note, the budget rows and the generated lists

**Serves:** deviation TOOL-dFurnishedOrders-32

- **Departs from:** `TOOL-dFurnishedOrders-32@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The files list holds the roles kit, its help page and its renders, the agent files among them
- **After:** The comment of the field in the role schema states the group, two budget rows price the added cases, and the generated lists, the ledger and these records move; no agent file changes, only the role index
- **Cause:** builder discovery
- **Reason:** The schema comment said an entry is one slot, and no agent file prints the field
- **Evidence:** `tools/roles/role-schema.toml`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-32
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
