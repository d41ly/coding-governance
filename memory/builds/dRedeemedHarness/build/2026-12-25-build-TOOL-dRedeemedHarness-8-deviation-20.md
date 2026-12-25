# TOOL-dRedeemedHarness-8 deviation 20 — the one writer of a coordination ref is in the driver, not in its library

**Serves:** deviation TOOL-dRedeemedHarness-8

- **Departs from:** `TOOL-dRedeemedHarness-8@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the Evidence table reads the feed arms refusal in tools/unattended/lib-unattended.sh, as its write_gov_ref
- **After:** nothing in the build moves: the feed block sets the stub door as S8 says, and the writer it reaches is the one the driver defines
- **Cause:** builder discovery
- **Reason:** the library holds no such function; the driver carries the block, and the suite sources the driver before the feed subshell runs
- **Evidence:** tools/unattended/unattended.sh#write_gov_ref
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-8
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
