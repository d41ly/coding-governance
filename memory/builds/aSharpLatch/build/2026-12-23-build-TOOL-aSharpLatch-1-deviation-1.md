# TOOL-aSharpLatch-1 deviation 1 — the step refused a gate's path glued to a variable, until 7be5ab922e ended it

**Serves:** deviation TOOL-aSharpLatch-1

- **Departs from:** `TOOL-aSharpLatch-1@rev-1` [3. Non-goals (OUT)]
- **Hand-off:** spec-to-code
- **Before:** the limits of the step are the unspaced quoted path, refused in error, and two left sides that stay admitted
- **After:** none stands; until 7be5ab922e the header and the README listed one more false refusal, a gate path glued to a variable that opens the value, by a plus or a comma with no space, and that commit admits the form and took it off both lists
- **Cause:** builder discovery
- **Reason:** the quote rule looks at the first character of the value, so a text that opens with a variable was stepped and its first word ended in the gate path; the spec holds the pattern as the draft passed it, and none of the 796 recorded commands has the form; deviation 4 records how the shipped pattern departs from section 4 and S2
- **Evidence:** tools/hooks/scratch-guard.js#ASSIGN_LEAD
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aSharpLatch under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSharpLatch-1
- **Made-by:** owner
- **Origin:** written
