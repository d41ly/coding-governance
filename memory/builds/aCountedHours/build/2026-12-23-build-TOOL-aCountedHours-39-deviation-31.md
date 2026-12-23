# TOOL-aCountedHours-39 deviation 31 — the row of AC2 for a first unit that consumes from the second needs one shared order

**Serves:** deviation TOOL-aCountedHours-39

- **Departs from:** TOOL-aCountedHours-39@rev-1 [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** the row changes the base fixture by the edge alone, and expects the second unit named by itself
- **After:** the arm and the probe give both units order 1 for that row; with an order of its own the second reads as waiting, and the line names nobody
- **Cause:** builder discovery
- **Reason:** the order gate of --dispatch refuses the second unit while the first, of an earlier order, is open, so the two statements hold together at a shared order alone
- **Evidence:** tools/unattended/unattended.test.sh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-39
- **Made-by:** lease-aCountedHours
- **Origin:** written
