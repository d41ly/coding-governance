# TOOL-dMendedShelf-1 deviation 4 — the walk reads a Bash ANSI-C quote, a rule beyond the design's table

**Serves:** deviation TOOL-dMendedShelf-1

- **Departs from:** `TOOL-dMendedShelf-1@rev-2` [4. Design, The walk]
- **Hand-off:** spec-to-code
- **Before:** the walk's table reads every Bash ' run to the next ', no escape inside, and names no rule for a $' run
- **After:** a Bash $' run, its $ not itself escaped, ends at the next ' no backslash escapes, so its \' closes nothing; one SW94 row holds the spelling, red against the BASE hook, and the hooks README names it
- **Cause:** builder discovery
- **Reason:** the goal reads the command in the shell's own order and bash reads \' inside $'...' as an escaped quote; a replay of an earlier walk over the node's transcripts refused a python -I -c $'...' command whose escaped apostrophes it paired as quotes, and a probe of the walk without this rule reads /tmp/q as a redirect of python -c $'s = \'a > /tmp/q\'\n', a target no shell writes
- **Evidence:** `tools/hooks/scratch-guard.js#readCommandWalk`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-1
- **Made-by:** lease-dMendedShelf
- **Origin:** written
