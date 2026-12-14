# TOOL-dFreeFlow-14 deviation 12 — AC6 over the tree at the pass names this pass's own deviation records until their fold lands

**Serves:** deviation TOOL-dFreeFlow-14

- **Departs from:** `TOOL-dFreeFlow-14@rev-2` [Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** §6 AC6: `deviation_join.py --host routed-commits` over the tree at the pass prints no `is not folded into its spec` line, and its summary counts `cutoff builds 1`.
- **After:** before the pass commit the tree prints no such line and counts `cutoff builds 1`; from the pass commit until the fold of TOOL-dFreeFlow-14 lands, the check names each of this pass's records departing from `TOOL-dFreeFlow-14@rev-2`, since spec 14 still reads rev-2, which is the check working as S3 states.
- **Cause:** builder discovery
- **Reason:** under build.divergence proceed-recorded a builder's own records join the population the check reads, and its spec moves past their revision only at the fold beside the next dispatch or before the close, so no tree at the pass can show the criterion's zero.
- **Evidence:** `tools/memory-tree/deviation_join.py#read_unfolded_records`; the host run before the commit printed no unfolded line and `cutoff builds 1`.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-14
- **Made-by:** lease-dFreeFlow
