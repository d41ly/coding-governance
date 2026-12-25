# TOOL-dRedeemedHarness-4 deviation 15 — the grammar arm probes eight values, not nine

**Serves:** deviation TOOL-dRedeemedHarness-4

- **Departs from:** `TOOL-dRedeemedHarness-4@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** the probe loop keeps its nine values, and AC6 reads one verdict on each of nine
- **After:** the loop keeps the eight values it held at base, and each gets one verdict
- **Cause:** builder discovery
- **Reason:** the count in the spec is one over the tree, and the design keeps the loop as it is
- **Evidence:** tools/unattended/runlog-writer.test.sh#check_ac13_units
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-4
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
