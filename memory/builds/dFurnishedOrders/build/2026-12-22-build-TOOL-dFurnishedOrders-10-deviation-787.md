# TOOL-dFurnishedOrders-10 deviation 787 — a PowerShell command is folded before it is split

**Serves:** deviation TOOL-dFurnishedOrders-10

- **Departs from:** `TOOL-dFurnishedOrders-10@rev-6` [4. The orientation class]
- **Hand-off:** spec-to-code
- **Before:** the words of a segment are folded from backslash to slash after the split
- **After:** the command of a shell tool other than Bash is folded before the split, and every scanned word after it
- **Cause:** builder discovery
- **Reason:** the segment reader takes a backslash as an escape and drops it, so a PowerShell path would reach the alternations with its separators gone
- **Evidence:** `tools/runlog/extract.py#derive_orientation_class`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-10
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
