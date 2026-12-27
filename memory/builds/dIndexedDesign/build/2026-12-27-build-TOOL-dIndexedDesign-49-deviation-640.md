# TOOL-dIndexedDesign-49 deviation 640 — the staged break of AC2 deletes both lines that carry the coverage clause, not one

**Serves:** deviation TOOL-dIndexedDesign-49

- **Departs from:** `TOOL-dIndexedDesign-49@rev-3` [§6 AC2]
- **Hand-off:** spec-to-code
- **Before:** AC2 deletes the design-exit arm line, one line, from the scratch copy and the coverage clause counts 0
- **After:** the staged break deletes each line of the copy that asserts the coverage clause, the arm at the move into BUILDING and the arm at the dispatch, and the clause then counts 0; no line of the driver or its suite changes
- **Cause:** builder discovery
- **Reason:** TOOL-dIndexedDesign-16 armed the clause at both verbs that read the Design exit, so with the dispatch arm alone deleted the clause is still armed by the other, and the probe rightly reads it so
- **Evidence:** `tools/unattended/unattended.test.sh#write_dx_policy`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-49
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
