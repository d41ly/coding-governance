# TOOL-dRedeemedHarness-1 deviation 4 — the stub-reader copy was already seeded by another build

**Serves:** deviation TOOL-dRedeemedHarness-1

- **Departs from:** `TOOL-dRedeemedHarness-1@rev-1` [4. Design, Call sites]
- **Hand-off:** spec-to-code
- **Before:** the stub-reader copy holds the driver and its library alone
- **After:** the every-module copy TOOL-dFurnishedOrders-27 added there is replaced by the helper call
- **Cause:** builder discovery
- **Reason:** that build landed after the spec base; its line copies gov_record.py and build_records.py too, which the spec keeps out of every fixture
- **Evidence:** tools/unattended/unattended.test.sh#run_stub_dispatch
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-1
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
