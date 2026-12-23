# TOOL-aSharpLatch-1 deviation 1 — the step refuses a gate's path glued to a variable, and the lists name it

**Serves:** deviation TOOL-aSharpLatch-1

- **Departs from:** `TOOL-aSharpLatch-1@rev-1` [3. Non-goals (OUT)]
- **Hand-off:** spec-to-code
- **Before:** the limits of the step are the unspaced quoted path, refused in error, and two left sides that stay admitted
- **After:** the header and the README list one more false refusal: a gate path glued to a variable that opens the value, by a plus or a comma with no space
- **Cause:** builder discovery
- **Reason:** the quote rule looks at the first character of the value, so a text that opens with a variable is stepped and its first word ends in the gate path; the spec holds the pattern as the draft passed it, and none of the 796 recorded commands has the form
- **Evidence:** tools/hooks/scratch-guard.js#ASSIGN_LEAD
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aSharpLatch under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSharpLatch-1
- **Made-by:** owner
- **Origin:** written
