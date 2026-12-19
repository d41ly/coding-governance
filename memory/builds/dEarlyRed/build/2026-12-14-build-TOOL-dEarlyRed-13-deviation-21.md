# TOOL-dEarlyRed-13 deviation 21 — the commit hook re-renders three generated regions Files touched does not name

**Serves:** deviation TOOL-dEarlyRed-13

- **Departs from:** `TOOL-dEarlyRed-13@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** §4 Files touched names this spec and the unit-5 ledger, and neither the build README nor TOOL-dEarlyRed-5's spec
- **After:** the pass commit also carries the pre-commit hook's own re-render of the build README's gen:build-units and route regions, this spec's gen:spec-records block and TOOL-dEarlyRed-5's gen:spec-records block, each a generated region and no authored line
- **Cause:** builder discovery
- **Reason:** closing this spec and writing a TOOL-dEarlyRed-5 deviation record move the derived record tables, which the memory-tree hook renders and stages at commit time
- **Evidence:** memory/builds/dEarlyRed/README.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-13
- **Made-by:** lease-dEarlyRed
