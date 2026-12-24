# TOOL-aLeashedReaper-3 deviation 8 — the template's comment on the tick changes too

**Serves:** deviation TOOL-aLeashedReaper-3

- **Departs from:** TOOL-aLeashedReaper-3@rev-2 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the template is in the write set for the comment on PROCMON_OWNER_BOUND_S alone
- **After:** the comment on PROCMON_OWNER_TICK_S changes too: on Windows the Git Bash start is normally one per tick for all the watchers of a repository, and no longer one for each live owner
- **Cause:** builder discovery
- **Reason:** the shared scan made the old sentence untrue, and an operator reads it when choosing the tick; no value of the template moves
- **Evidence:** tools/process-monitor/process-monitor.template.conf
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLeashedReaper that builds rev-2, under build.divergence proceed-recorded; the build's driver asked for it in the message that ordered this commit
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLeashedReaper-3
- **Made-by:** owner
- **Origin:** written
