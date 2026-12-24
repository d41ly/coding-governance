# TOOL-dSteadyHold-9 deviation 40 — the policy fixtures leg's guard is widened, outside Files touched

**Serves:** deviation TOOL-dSteadyHold-9

- **Departs from:** `TOOL-dSteadyHold-9@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names tools/policy/check_policy.py alone
- **After:** the leg's guard in tools/govkit/registry.toml, which leg_factory.py renders into tools/gate-legs.json, gains six paths, one of them the roles agents folder in place of one agent file
- **Cause:** builder discovery
- **Reason:** the fixture's own guard-trace and fixtures-guard-census checks red on each file a case reads that no guard entry covers
- **Evidence:** tools/govkit/registry.toml
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-9
- **Made-by:** lease-dSteadyHold
- **Origin:** written
