# TOOL-dEarlyRed-2 deviation 2 — arm 31 evidence carries a lead line for ac6b, ac4b and ac6a beyond the exit code and first three lines

**Serves:** deviation TOOL-dEarlyRed-2

- **Departs from:** `TOOL-dEarlyRed-2@rev-2` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** a failing case prints the exit code and its first three R9 lines, or its first three output lines where it printed none
- **After:** those lines, after a lead: ac6b the expected count, ac4b each slot whose index shapes differ from its file (up to three), ac6a whether the plant landed
- **Cause:** builder discovery
- **Reason:** ac4b reds with the renderer at exit 0 when the index and the files disagree, and its first output lines are load-set notes naming nothing, so S6 as written would not name the cause the goal and F1 need; ac6a cause (a) is likewise invisible in the checker output
- **Evidence:** `tools/roles/adopt-roles.test.sh#report`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-2
- **Made-by:** lease-dEarlyRed
