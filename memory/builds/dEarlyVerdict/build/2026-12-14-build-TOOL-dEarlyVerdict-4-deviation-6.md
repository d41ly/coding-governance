# TOOL-dEarlyVerdict-4 deviation 6 — the selection arm grows the hook suite's shell-role row too

**Serves:** deviation TOOL-dEarlyVerdict-4

- **Departs from:** `TOOL-dEarlyVerdict-4@rev-1` [§4 Rollout]
- **Hand-off:** spec-to-code
- **Before:** the block grows the shell-role row of .githooks/pre-commit, and the close admits that one grown row through ratchet.py widen shell-role
- **After:** the AC4 selection arm also grows the shell-role row of .githooks/pre-commit.test.sh, so the close widen names both rows; this pass writes no widen record for either
- **Cause:** builder discovery
- **Reason:** S5 adds shell lines to .githooks/pre-commit.test.sh, which holds its own shrink-only shell-role row, so a close that widened only the hook row would leave portability (shell lines only shrink) red on the suite
- **Evidence:** memory/project/shell-role.txt@1e78076c:5, the row of .githooks/pre-commit.test.sh at 246
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-4
- **Made-by:** lease-dEarlyVerdict
