# TOOL-dRedeemedHarness-2 deviation 10 — the kit gate's script refuses an agent's run, so its criteria are observed on the changed fragments

**Serves:** deviation TOOL-dRedeemedHarness-2

- **Departs from:** `TOOL-dRedeemedHarness-2@rev-2` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** the kit gate's script runs only over that copy, in AC1, AC2, AC5, AC6, AC7 and AC8
- **After:** each check's own lines were cut from the changed script and run over the fixture's kit copy, with every staged break; the script itself did not run, and AC8's whole run is owed
- **Cause:** builder discovery
- **Reason:** the script answers exit 77 to an agent with no opt-in typed by the owner, in the fixture too, so no pass can start it
- **Evidence:** tools/unattended/check-unattended.sh#read_argv_flags
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-2
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
