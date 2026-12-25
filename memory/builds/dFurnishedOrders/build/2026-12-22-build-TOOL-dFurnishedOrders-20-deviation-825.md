# TOOL-dFurnishedOrders-20 deviation 825 — read_order_problems takes the render's one cached seed read

**Serves:** deviation TOOL-dFurnishedOrders-20

- **Departs from:** `TOOL-dFurnishedOrders-20@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S5 gives read_order_problems the arguments root, slug, unit, item and question and has it call read_item_seed
- **After:** read_order_problems takes root, item and the cached read the legacy and code slots share, and answers the block, its fence and its ids; the seed read stays one per order
- **Cause:** builder discovery
- **Reason:** The landed code slot already settled one seed read per order through that cache, so a second call would run the loop kit's seed command again
- **Evidence:** `tools/roles/handoff.py#read_order_problems`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-20
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
