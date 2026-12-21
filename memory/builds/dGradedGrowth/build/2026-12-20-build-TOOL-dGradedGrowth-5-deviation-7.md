# TOOL-dGradedGrowth-5 deviation 7 — the files touched omit the ledger and the generated files the asks and the status re-render

**Serves:** deviation TOOL-dGradedGrowth-5

- **Departs from:** `TOOL-dGradedGrowth-5@rev-1` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** the list names the seen-red record and `BACKLOG.md` alone
- **After:** the pass also writes its acceptance ledger and re-renders the build README, `memory/backlog/TOOL.md`, `memory/LIVE.md` and the generated records table of dFreeFlow's specs 13, 14 and 15
- **Cause:** builder discovery
- **Reason:** a closed unit owes a ledger line per criterion, and each render goes stale when an ask, a status or a record's `Serves` line moves
- **Evidence:** `tools/memory-tree/gen_build_index.py`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-5
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
