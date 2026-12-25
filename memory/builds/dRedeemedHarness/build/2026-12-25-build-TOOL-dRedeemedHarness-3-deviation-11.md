# TOOL-dRedeemedHarness-3 deviation 11 — the own-id reader has five call sites in three functions

**Serves:** deviation TOOL-dRedeemedHarness-3

- **Departs from:** `TOOL-dRedeemedHarness-3@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** the driver's four callers use it
- **After:** five call sites changed name: three in `check_carry_forward`, one in the build-complete term and one in the specs-audited item
- **Cause:** builder discovery
- **Reason:** the count in the spec is one short of the tree
- **Evidence:** tools/unattended/unattended.sh#check_carry_forward
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-3
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
