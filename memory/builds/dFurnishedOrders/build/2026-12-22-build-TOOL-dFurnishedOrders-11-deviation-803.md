# TOOL-dFurnishedOrders-11 deviation 803 — the cut takes the lines that close a slot

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** The cut takes rows, cap and rest, and its cut line names one ledger's home
- **After:** It takes an optional tail of lines priced inside the cap and never cut, and where several ledgers hold rows the rest names the read verb
- **Cause:** builder discovery
- **Reason:** The not seeded line closes the body and AC4 holds the whole body to the cap, which a list of homes could pass
- **Evidence:** `tools/roles/roles_lib.py#derive_slot_cut`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
