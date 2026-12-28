# TOOL-dIndexedDesign-46 deviation 638 — unit 35 has no pass commit of its own, so AC15 reads its suites another way

**Serves:** deviation TOOL-dIndexedDesign-46

- **Departs from:** `TOOL-dIndexedDesign-46@rev-6` [§6 AC15]
- **Hand-off:** spec-to-code
- **Before:** git show --stat over the pass commit of TOOL-dIndexedDesign-35 lists no suite
- **After:** that unit closed with nothing left to build, its scope landing in the pass of TOOL-dIndexedDesign-16, whose commit does list suites; AC15 is observed by that commit's diff of the harness suite, which adds no line naming the slot count
- **Cause:** builder discovery
- **Reason:** the criterion was written before the two units were built together
- **Evidence:** memory/builds/dIndexedDesign/build/2026-12-26-build-TOOL-dIndexedDesign-35-1-acceptance-ledger.md#Evidences
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-46
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
