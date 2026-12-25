# TOOL-aCountedHours-39 deviation 46 — the run waits only for a unit with a running call

**Serves:** deviation TOOL-aCountedHours-39

- **Departs from:** TOOL-aCountedHours-39@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** start: none with a unit in flight means wait for a return
- **After:** the hand-out, the verbs guide and the help page say that in flight means dispatched with no pass commit on the run's branch yet, and that only a unit with a running call in this session is waited for; any other one is settled from its pass branch, by --merge, or by --remove and a new dispatch or a defer row
- **Cause:** review finding
- **Reason:** closing review H4: a pass that died or came back with no commit keeps its lane, so a resumed run could wait for a return that never comes
- **Evidence:** tools/workflows/unattended-build.template.js and tools/unattended/VERBS.template.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-39
- **Made-by:** lease-aCountedHours
- **Origin:** written
