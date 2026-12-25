# TOOL-aCountedHours-39 deviation 51 — a pass commit with no verdict gets its pass legs

**Serves:** deviation TOOL-aCountedHours-39

- **Departs from:** TOOL-aCountedHours-39@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** a pass's legs start over its commit when its call returns
- **After:** the same four texts also start the legs of a pass commit brought back with no return, over its fork point, and of every pass commit already on the run's branch for which this session cannot show a verdict, before any unit that consumes from it or shares a declared file with it
- **Cause:** review finding
- **Reason:** closing review round 2, M3: after a session death finished work was merged with no check behind it, so a unit that depends on it had no verdict to wait for
- **Evidence:** tools/workflows/unattended-build.template.js and tools/unattended/VERBS.template.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-39
- **Made-by:** lease-aCountedHours
- **Origin:** written
