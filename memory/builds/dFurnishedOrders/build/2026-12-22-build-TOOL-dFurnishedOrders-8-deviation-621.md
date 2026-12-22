# TOOL-dFurnishedOrders-8 deviation 621 — the tags are asked once per process, side by side

**Serves:** deviation TOOL-dFurnishedOrders-8

- **Departs from:** `TOOL-dFurnishedOrders-8@rev-4` [scope]
- **Hand-off:** spec-to-code
- **Before:** each declared slice is one run of gov_tag.py where.
- **After:** each distinct tag is one run per process, the first alone and the rest in a pool of eight, its answer kept for every role naming it.
- **Cause:** builder discovery
- **Reason:** one run costs about three seconds and the roles declare sixteen entries, so one run per entry in turn would add most of a minute to every render, check and handoff.
- **Evidence:** `tools/roles/roles_lib.py#read_slice_rows`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-8
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
