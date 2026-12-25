# TOOL-aCountedHours-31 deviation 17 — an odd backtick in double quotes reads as open

**Serves:** deviation TOOL-aCountedHours-31

- **Departs from:** `TOOL-aCountedHours-31@rev-1` [4. Design / What the replay showed]
- **Hand-off:** spec-to-code
- **Before:** a backtick pair in double quotes is one unit, and the replay reads four commands as open
- **After:** a backtick with no partner in double quotes runs to the end of the text, so the command is open; the replay reads eight, the four of the spec and four searches quoting three backticks
- **Cause:** builder discovery
- **Reason:** bash -n refuses such a command with an unexpected end of file, so it runs nothing, and none of the eight names the script
- **Evidence:** tools/hooks/scratch-guard.js#buildLexedView
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-31
- **Made-by:** lease-aCountedHours
- **Origin:** written
