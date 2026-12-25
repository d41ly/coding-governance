# TOOL-dSteadyBar-8 deviation 12 — commit-msg calls load_python at four sites, not three

**Serves:** deviation TOOL-dSteadyBar-8

- **Departs from:** `TOOL-dSteadyBar-8@rev-1` [4. Design, S2 to S4, the wrong-shell refusal]
- **Hand-off:** spec-to-code
- **Before:** commit-msg has three load_python calls, one of which read code 2, and all three now stop
- **After:** load_python exits 2 itself, so its fourth call stops too: the refusal journal's, inside write_refusal_exit, where a refusal then ends with status 2 instead of the refusing check's own
- **Cause:** builder discovery
- **Reason:** the spec counts the three grading arms and leaves out the journal call; the commit is refused there either way
- **Evidence:** .githooks/commit-msg#write_refusal_exit
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-8
- **Made-by:** lease-dSteadyBar
- **Origin:** written
