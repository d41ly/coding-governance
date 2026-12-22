# TOOL-dFurnishedOrders-10 deviation 788 — a call written twice under one id counts once

**Serves:** deviation TOOL-dFurnishedOrders-10

- **Departs from:** `TOOL-dFurnishedOrders-10@rev-6` [2. Scope S2]
- **Hand-off:** spec-to-code
- **Before:** the count is over the tool_use blocks of the agent
- **After:** a block whose id was already counted in that transcript is skipped; a block with no id always counts
- **Cause:** builder discovery
- **Reason:** a transcript can replay a record, and the extractor already keeps only the first copy of one
- **Evidence:** `tools/runlog/extract.py#read_transcript_orientation`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-10
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
