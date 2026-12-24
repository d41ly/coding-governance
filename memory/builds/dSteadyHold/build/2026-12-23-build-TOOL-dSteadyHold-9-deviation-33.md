# TOOL-dSteadyHold-9 deviation 33 — the held log holds eight WRONG checks, not four

**Serves:** deviation TOOL-dSteadyHold-9

- **Departs from:** `TOOL-dSteadyHold-9@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** the held-step log holds four WRONG checks and one traceback
- **After:** eight WRONG checks were read and all eight are green: the four mirror ones, one of guard-other-paths, two of resolution-derived-default and one of mirror-worktree-loosened
- **Cause:** builder discovery
- **Reason:** a grep of the log counts eight, and the build's goal is the policy fixtures green
- **Evidence:** tools/policy/check_policy.py#READER_FILES
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-9
- **Made-by:** lease-dSteadyHold
- **Origin:** written
