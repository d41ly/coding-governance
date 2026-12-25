# TOOL-dMendedShelf-1 deviation 25 — a substitution left open inside a quoted run fails closed for a role agent

**Serves:** deviation TOOL-dMendedShelf-1

- **Departs from:** `TOOL-dMendedShelf-1@rev-3` [4. Design, The walk]
- **Hand-off:** spec-to-code
- **Before:** a quote left open still takes the rest of the text, as today, and the scan reads nothing more of it
- **After:** the walk still blanks the rest, and also reports unread when a substitution inside a " run, or the run holding one, is left open; checkShellWrites throws on it for a role agent, which main refuses through guard-threw.shell-arm, and the main loop is never judged by it; one SW94 row holds it
- **Cause:** builder discovery
- **Reason:** the closing diff review's B1 fix, as its brief states it, has a role agent's call fail closed where the walk cannot read a substitution inside a quoted run; a shell refuses to run such a command, so the refusal costs no real write, while a misread close would hide every later write
- **Evidence:** `tools/hooks/scratch-guard.js#checkShellWrites`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-1
- **Made-by:** lease-dMendedShelf
- **Origin:** written
