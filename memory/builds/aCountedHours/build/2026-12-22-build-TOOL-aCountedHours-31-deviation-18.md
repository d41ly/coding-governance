# TOOL-aCountedHours-31 deviation 18 — a shift inside double parentheses opens no heredoc

**Serves:** deviation TOOL-aCountedHours-31

- **Departs from:** `TOOL-aCountedHours-31@rev-1` [4. Design / The view]
- **Hand-off:** spec-to-code
- **Before:** a double less-than sign and its tag open a heredoc in Bash, with here-strings the one exception
- **After:** inside a double parenthesis the sign is a shift and opens nothing
- **Cause:** builder discovery
- **Reason:** an arithmetic shift on one line would else leave every later line in a heredoc that never ends, and refuse a sound command
- **Evidence:** tools/hooks/scratch-guard.js#buildLexedView
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-31
- **Made-by:** lease-aCountedHours
- **Origin:** written
