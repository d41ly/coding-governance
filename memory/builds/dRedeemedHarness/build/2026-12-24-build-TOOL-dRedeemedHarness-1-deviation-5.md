# TOOL-dRedeemedHarness-1 deviation 5 — two suites ask the helper once before their first fixture

**Serves:** deviation TOOL-dRedeemedHarness-1

- **Departs from:** `TOOL-dRedeemedHarness-1@rev-1` [5. Production-readiness checklist, perf]
- **Hand-off:** spec-to-code
- **Before:** a second fixture of the same home reuses the list and skips both reads
- **After:** the brief-recorded and pass-order suites seed one throwaway tree at their own level, before the first mkfixture
- **Cause:** builder discovery
- **Reason:** every mkfixture runs in a command substitution, so a list kept inside it is lost and each fixture would pay both reads
- **Evidence:** tools/unattended/check-pass-order.test.sh#mkfixture
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-1
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
