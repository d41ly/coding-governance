# TOOL-aNamedLanding-2 deviation 6 — the shared step says when a declaration went unread

**Serves:** deviation TOOL-aNamedLanding-2

- **Departs from:** `TOOL-aNamedLanding-2@rev-2` [§4 The shared step]
- **Hand-off:** spec-to-code
- **Before:** `read_declared_tip` takes four arguments, never reads a local ref, and answers a commit this clone lacks as nothing declared, with no reason
- **After:** a fifth argument names the tracking ref of HEAD's branch. Where the commit is absent and that ref's tree holds `.governance/landing-branch`, readable or not, the step still answers 0 with nothing declared, and sets `LT_UNKNOWN=1` with the reason in `LT_WHY`. No branch name is read from the ref, and with no such file there the answer is what it was
- **Cause:** review finding
- **Reason:** finding M3 of the closing review's round 1 report: an unread declaration read as none, so callers went on with the default branch. The run can write a tracking ref, so the ref only ever withholds an answer
- **Evidence:** the unread-declaration arms of `tools/unattended/unattended.test.sh`, `tools/unattended/check-unattended.test.sh` and `tools/unattended/check-pass-order.test.sh`, each red over the commit this pass starts from
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-2 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-2
- **Made-by:** owner
- **Origin:** written
