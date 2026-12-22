# TOOL-dFurnishedOrders-7 deviation 738 — line citations of the driver and the backlog module are stale

**Serves:** deviation TOOL-dFurnishedOrders-7

- **Departs from:** `TOOL-dFurnishedOrders-7@rev-7` [§2 S7]
- **Hand-off:** spec-to-code
- **Before:** `write_ask_rows`, `read_roster_family`, `derive_ask_seq` and `resolve_kit_dir` are cited at line numbers
- **After:** each symbol stands in its file at another line, and was found by name
- **Cause:** builder discovery
- **Reason:** the files moved since the spec's base
- **Evidence:** `tools/unattended/unattended.sh#write_ask_rows`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-7
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
