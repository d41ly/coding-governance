# TOOL-dRedeemedHarness-8 deviation 21 — the suite's own session is the pinned UUID, not fixture-session

**Serves:** deviation TOOL-dRedeemedHarness-8

- **Departs from:** `TOOL-dRedeemedHarness-8@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** the loop of S2 lists the session `fixture-session`, and AC2 reads that name off the lease
- **After:** the loop binds `"$CLAUDE_CODE_SESSION_ID"`, the id the prologue exports, and the probe of AC2 reads 00000000-0000-4000-8000-000000000016 off the lease
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-16 gave the prologue a session id of the UUID shape, so no `fixture-session` is left in the suite, and naming the variable keeps the loop right if the id changes again
- **Evidence:** tools/unattended/unattended.test.sh#write_away_transcript
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-8
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
