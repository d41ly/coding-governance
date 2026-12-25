# TOOL-dRedeemedHarness-3 deviation 31 — check 2 asks the verdict's own reader whether the owner stopped a chain

**Serves:** deviation TOOL-dRedeemedHarness-3

- **Departs from:** `TOOL-dRedeemedHarness-3@rev-3` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the audited-ids join is set aside where the chain record's last line is an owner's stop and git lists the path it cites
- **After:** the join is set aside where `read_owner_stop`, the library function `derive_chain_verdict` now also reads, answers the stop row of the highest round, and the path it cites is tracked and directly under the build's prompts folder, by `check_stop_path`, which the verb shares
- **Cause:** builder discovery
- **Reason:** the closing review's item M1: a hand-written stop row of an earlier round, or one citing any tracked file, silenced a forged audit claim while the verdict went on reading the claimed ids
- **Evidence:** tools/unattended/lib-unattended.sh#read_owner_stop
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-3
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
