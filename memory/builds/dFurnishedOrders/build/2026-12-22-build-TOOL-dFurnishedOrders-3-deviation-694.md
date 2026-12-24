# TOOL-dFurnishedOrders-3 deviation 694 — a notice repeats once per call and not once per source

**Serves:** deviation TOOL-dFurnishedOrders-3

- **Departs from:** `TOOL-dFurnishedOrders-3@rev-4` [S3]
- **Hand-off:** spec-to-code
- **Before:** A pair repeated within one source is kept once
- **After:** A pair is kept once per transcript file and agent call, so two agents whose returns matched the same patterns are two events
- **Cause:** builder discovery
- **Reason:** Deduplicated on the source alone the second agent's match would be lost, while the queued, attached and delivered copies of one notification still count once
- **Evidence:** `tools/runlog/extract.py#build_notice_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-3
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
