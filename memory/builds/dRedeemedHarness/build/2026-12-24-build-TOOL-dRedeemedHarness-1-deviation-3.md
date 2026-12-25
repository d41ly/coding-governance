# TOOL-dRedeemedHarness-1 deviation 3 — the gate suite makes its trees repositories before it seeds

**Serves:** deviation TOOL-dRedeemedHarness-1

- **Departs from:** `TOOL-dRedeemedHarness-1@rev-1` [4. Design, The helper]
- **Hand-off:** spec-to-code
- **Before:** the helper runs git init at the tool root where no repository holds it, and only write_switch_fixture moves its own git init above the copies
- **After:** seed_loop_kit makes the tree a repository first, so the helper finds one and makes none
- **Cause:** builder discovery
- **Reason:** three of that suite trees are seeded before their git init, and a repository made at the tool root alone would nest inside the tree and commit as a gitlink
- **Evidence:** tools/unattended/check-unattended.test.sh#seed_loop_kit
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-1
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
