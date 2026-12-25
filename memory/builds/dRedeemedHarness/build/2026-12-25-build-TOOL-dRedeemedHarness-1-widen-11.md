# TOOL-dRedeemedHarness-1 widen 11 — shell-role widened

**Serves:** widen TOOL-dRedeemedHarness-1

- **Population:** shell-role
- **Keys:** `tools/unattended/check-brief-recorded.test.sh`, `tools/unattended/check-pass-order.test.sh`
- **Reason:** each suite's fixture calls seed_fixture_kits in place of a typed file list, which adds five code lines
- **Caused-by:** TOOL-dRedeemedHarness-1
