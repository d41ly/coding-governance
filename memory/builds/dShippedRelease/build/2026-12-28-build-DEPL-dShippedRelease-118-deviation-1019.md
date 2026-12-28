# DEPL-dShippedRelease-118 deviation 1019 — a confirmed verdict in another spelling is refused by the new line and no longer by one of its own

**Serves:** deviation DEPL-dShippedRelease-118

- **Departs from:** `DEPL-dShippedRelease-118@rev-4` [2]
- **Hand-off:** spec-to-code
- **Before:** S1 flags a value outside the set. DEPL-dShippedRelease-85 already refused Confirmed and its like, in a sentence that names the cell, and the spec does not say which of the two lines stands.
- **After:** The older test is gone and check_row_verdicts answers for every such cell. The disposal prints how many findings are not adjudicated, exit 2, and the help page says what to do about a word like Confirmed.
- **Cause:** builder discovery
- **Reason:** Two rules over one cell would each need a reader to know which one speaks first, and S2 states one line for what S1 flags.
- **Evidence:** `tools/loop/deploy_items.py#check_row_verdicts`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-118
- **Made-by:** lease-dShippedRelease
- **Origin:** written
