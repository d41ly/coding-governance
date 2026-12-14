# TOOL-dEarlyVerdict-8 deviation 13 — the lander ask carries a KEEP row, so the closed build's open ask answers V10

**Serves:** deviation TOOL-dEarlyVerdict-8

- **Departs from:** `TOOL-dEarlyVerdict-8@rev-1` [2. Scope (IN), S5]
- **Hand-off:** spec-to-code
- **Before:** S5 files the ask through the record door and nothing else, its row derived OPEN
- **After:** BACKLOG.md also carries KEEP · TOOL-dEarlyVerdict-9, naming tools/push-main.sh as a sibling session's file, so the ask stays live past the close
- **Cause:** builder discovery
- **Reason:** this unit is the build's last, so its CLOSED header finishes dEarlyVerdict, and the build index's V10 verdict refused the commit: a finished build holding an ask that derives OPEN with no status row; KEEP is the row that answers V10 and derives no status
- **Evidence:** tools/memory-tree/README.md#V10
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-8
- **Made-by:** lease-dEarlyVerdict
