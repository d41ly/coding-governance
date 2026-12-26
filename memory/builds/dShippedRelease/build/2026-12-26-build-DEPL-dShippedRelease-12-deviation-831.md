# DEPL-dShippedRelease-12 deviation 831 — an attended fetch that fails is recorded unreachable under its exit 2

**Serves:** deviation DEPL-dShippedRelease-12

- **Departs from:** `DEPL-dShippedRelease-12@rev-6` [4, The classes]
- **Hand-off:** spec-to-code
- **Before:** An exit 2 is the class `argument`, keyed by no commit and leaving no record.
- **After:** An exit 2 leaves no record, except where the attended landing's own fetch failed, which exits 2 today and is recorded `unreachable`; `--land` gives that failure exit 3.
- **Cause:** builder discovery
- **Reason:** S7 says exit codes keep their meanings, and the attended path spells a remote that did not answer 2, so the exit alone would call a dead remote the caller's mistake.
- **Evidence:** `tools/push-main.sh#write_landing_outcome`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-12
- **Made-by:** lease-dShippedRelease
- **Origin:** written
