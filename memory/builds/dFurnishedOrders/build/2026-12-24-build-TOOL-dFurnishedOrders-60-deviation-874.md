# TOOL-dFurnishedOrders-60 deviation 874 — AC20's search finds an older reader of the same name

**Serves:** deviation TOOL-dFurnishedOrders-60

- **Departs from:** `TOOL-dFurnishedOrders-60@rev-3` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC20 wants git grep of read_leg_row over tools/ to print nothing
- **After:** No parser was built. The search prints the reader of the attributed bar in attr_cache.py and the leg-row helper of the govkit suite, both older than this build's base, and nothing else
- **Cause:** builder discovery
- **Reason:** The criterion observes that this build adds no second parse of a .leg row, which holds; the name was already taken by TOOL-dEarlyRed-5 at 27ef06cc6e, where the spec was grounded
- **Evidence:** `tools/run-gates/attr_cache.py#read_leg_row`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-60
- **Made-by:** owner
- **Origin:** written
