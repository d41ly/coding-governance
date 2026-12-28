# TOOL-aHonedEdge-11 deviation 19 — the plant smaller takes 13 runs and not 12

**Serves:** deviation TOOL-aHonedEdge-11

- **Departs from:** `TOOL-aHonedEdge-11@rev-1` [§6]
- **Hand-off:** spec-to-code
- **Before:** AC11 wants bench runs to rise by 12, derived from work_runs and trees
- **After:** it rises by 13, and by 13 with the module of before; the arm adds the trees that gave a traceback to the derived 12
- **Cause:** builder discovery
- **Reason:** one of the four tried trees deletes the rows and ends in a traceback, so it is tried and not kept
- **Evidence:** tools/improve/selftest.py#check_rules
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-11
- **Made-by:** lease-aHonedEdge
- **Origin:** written
