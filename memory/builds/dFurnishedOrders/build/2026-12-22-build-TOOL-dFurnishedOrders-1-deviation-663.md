# TOOL-dFurnishedOrders-1 deviation 663 — the fact line's arm renders the builder's order

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [AC7]
- **Hand-off:** spec-to-code
- **Before:** The criterion renders the spec writer's order over a scratch build
- **After:** The arm and the probe render the builder's order
- **Cause:** builder discovery
- **Reason:** The spec writer's order needs a filled brief and a session card, which a roles-kit fixture lacks, and the mark is cut without reading the role
- **Evidence:** `tools/roles/handoff.py#read_stale_records`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
