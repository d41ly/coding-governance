# TOOL-dFurnishedOrders-29 deviation 849 — a workflow log line's label need not read stage:label

**Serves:** deviation TOOL-dFurnishedOrders-29

- **Departs from:** `TOOL-dFurnishedOrders-29@rev-11` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 has each log line that opens with a <stage>:<label> head go to derive_notices, and the event's src name that pair
- **After:** Any bracketed label ahead of the harness notice is admitted, and src is that label where its spelling is a label's, else workflow
- **Cause:** builder discovery
- **Reason:** The logs of landed runs carry labels with spaces and separators, so the spec's one spelling would drop their notices
- **Evidence:** `tools/runlog/extract.py#extract_session`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-29
- **Made-by:** owner
- **Origin:** written
