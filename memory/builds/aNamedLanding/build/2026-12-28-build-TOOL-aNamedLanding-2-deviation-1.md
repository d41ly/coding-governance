# TOOL-aNamedLanding-2 deviation 1 — the gate follows the file through the shared step, with a runner that makes no call

**Serves:** deviation TOOL-aNamedLanding-2

- **Departs from:** `TOOL-aNamedLanding-2@rev-1` [§4 The four readers]
- **Hand-off:** spec-to-code
- **Before:** the gate calls `read_landing_sh` alone and matches the declared row itself, in the answer it already holds
- **After:** the gate calls `read_declared_tip`, handing it a runner that returns the status of the `--heads` call and leaves its answer in place, so it still makes no third call
- **Cause:** builder discovery
- **Reason:** the exact row match and the words of each refusal then have one spelling and not two, which is the bug class two-answers-to-one-question; what the gate asks, takes and refuses is what the spec says
- **Evidence:** a git shim counts two `ls-remote` calls over a followed, a two-line and an unheld declaration; `tools/unattended/check-unattended.sh`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aNamedLanding-2 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-2
- **Made-by:** owner
- **Origin:** written
