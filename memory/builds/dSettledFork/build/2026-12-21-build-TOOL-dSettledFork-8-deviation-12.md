# TOOL-dSettledFork-8 deviation 12 — the park-clause arm sits in region 4, where write_tracking_policy and the stub roles kit copy live

**Serves:** deviation TOOL-dSettledFork-8

- **Departs from:** `TOOL-dSettledFork-8@rev-1` [4. Design, The park clause (S4)]
- **Hand-off:** spec-to-code
- **Before:** a new arm sits beside the pin of the close's override refusal, fail 104, in region 8, and calls render_park_clause under resolve, under park-item set by write_tracking_policy, and under a stub reader that refuses
- **After:** the arm is built in region 4 after the TOOL-dSettledFork-1 AC6 block, in an in_shard 4 block opened at that top-level seam, and its refusing-reader reading sits beside run_stub_dispatch's stub reader over the driver copy; region 8 keeps only the rewritten fail 104 pin
- **Cause:** builder discovery
- **Reason:** write_tracking_policy and the driver copy with its stub roles kit are defined only inside region 4's block, so an arm in region 8 could reach neither when its shard runs alone; the region 4 block measured 2861 lines at af91b826, past the suite's own 2500-line block arm, so the seam split leaves its longest block at 2325
- **Evidence:** tools/unattended/unattended.test.sh#write_tracking_policy
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-8
- **Made-by:** lease-dSettledFork
- **Origin:** written
