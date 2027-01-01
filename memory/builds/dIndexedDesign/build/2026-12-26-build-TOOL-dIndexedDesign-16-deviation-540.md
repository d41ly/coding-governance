# TOOL-dIndexedDesign-16 deviation 540 — a coverage reading waits where the caller commits the authored specs

**Serves:** deviation TOOL-dIndexedDesign-16

- **Departs from:** `TOOL-dIndexedDesign-16@rev-7` [§2 S8]
- **Hand-off:** spec-to-code
- **Before:** under every-exit with no spec audit declared the build harness runs one coverage-only review before the hand-out
- **After:** where the caller passes commitSpecs false and a spec was authored, no review runs and nextAction orders the reading after the caller's commit; where every unit is terminal none runs either
- **Cause:** builder discovery
- **Reason:** a review is pinned at a blob history holds, and an uncommitted spec has none, so the resolver would refuse the whole call
- **Evidence:** `tools/workflows/unattended-build.template.js#coverageHeld`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-16
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
