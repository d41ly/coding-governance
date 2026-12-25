# TOOL-dRedeemedHarness-1 deviation 1 — the policy read opens the preset store by name

**Serves:** deviation TOOL-dRedeemedHarness-1

- **Departs from:** `TOOL-dRedeemedHarness-1@rev-1` [4. Design, The helper]
- **Hand-off:** spec-to-code
- **Before:** policy.validate("") is the policy read, and it opens catalogue.toml and presets.toml
- **After:** the policy read is policy.validate("") then policy.read_kit_presets(), which opens presets.toml
- **Cause:** builder discovery
- **Reason:** validate over an empty text never opens presets.toml, so the derived list lacked a file the spec names and the driver can reach through a preset
- **Evidence:** tools/policy/policy.py#read_kit_presets
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-1
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
