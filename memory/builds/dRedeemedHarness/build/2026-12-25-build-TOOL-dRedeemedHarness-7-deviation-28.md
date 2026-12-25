# TOOL-dRedeemedHarness-7 deviation 28 — a failed open of the fetch stamp counts only where a rename is atomic

**Serves:** deviation TOOL-dRedeemedHarness-7

- **Departs from:** `TOOL-dRedeemedHarness-7@rev-2` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC4 has 200 reads beside 200 stamp writes read 0 dashes on every host, whatever made the reader print one
- **After:** the arm counts a stamp opened and found torn on every host, and an open that failed only outside MSYS and Cygwin; the reader is told apart by its own stderr
- **Cause:** builder discovery
- **Reason:** with a writer that writes, 2 of 1800 reads on this Windows node found no file while mv replaced it, so the arm as specced reds at random on the held job, whose runner is windows-latest, and the spec admits no other driver change
- **Evidence:** tools/unattended/unattended.sh#read_claims
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-7
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
