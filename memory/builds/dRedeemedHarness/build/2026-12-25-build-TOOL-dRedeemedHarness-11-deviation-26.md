# TOOL-dRedeemedHarness-11 deviation 26 — the fixture binds the suite's own session id

**Serves:** deviation TOOL-dRedeemedHarness-11

- **Departs from:** `TOOL-dRedeemedHarness-11@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** init_su_fixture binds a session named fixture-session
- **After:** init_su_fixture binds the session the suite exports as CLAUDE_CODE_SESSION_ID, and owner-session
- **Cause:** builder discovery
- **Reason:** the suite exports a UUID as its session id and no driver call runs under fixture-session, so binding that name leaves the preflight refused no-binding
- **Evidence:** tools/unattended/unattended.test.sh#init_su_fixture
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-11
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
