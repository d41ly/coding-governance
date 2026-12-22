# TOOL-dFurnishedOrders-19 deviation 706 — two of the minted readers take the folder they read from

**Serves:** deviation TOOL-dFurnishedOrders-19

- **Departs from:** `TOOL-dFurnishedOrders-19@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** `read_upstream_rows` takes the work order alone and `render_return_schema` the role and its rows
- **After:** The first takes the repository root and the second the kit folder as a last, optional argument, each defaulting to the call the criteria make
- **Cause:** builder discovery
- **Reason:** The return check reads a work order under the root it was given, and a rendered order reads the catalogue its own kit folder holds
- **Evidence:** `tools/roles/roles_lib.py#read_upstream_rows`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-19
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
