# TOOL-dEarlyVerdict-1 deviation 1 — the commit-msg red-fix arm is F12, since F11 already names another fixture

**Serves:** deviation TOOL-dEarlyVerdict-1

- **Departs from:** `TOOL-dEarlyVerdict-1@rev-1` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the second New arm is an F11 beside F10's commit-msg fixture in tools/memory-tree/transition-audit.test.sh
- **After:** the arm is F12, after F10's block; F11 stays the callables fixture it already was, and F12 also asserts AC9
- **Cause:** builder discovery
- **Reason:** transition-audit.test.sh already holds an F11 heading, the callables units 12 and 13 consume, so a second F11 would make the label name two fixtures
- **Evidence:** tools/memory-tree/transition-audit.test.sh@f9d213b9:479
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-1
- **Made-by:** lease-dEarlyVerdict
