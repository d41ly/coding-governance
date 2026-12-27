# TOOL-dIndexedDesign-10 deviation 583 — a fifth recipe fixture carried no step_selector line

**Serves:** deviation TOOL-dIndexedDesign-10

- **Departs from:** `TOOL-dIndexedDesign-10@rev-6` [§4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** four recipe fixtures of the unattended suite hold a toml fence and no step_selector line, and S3 would refuse each
- **After:** content/pb-own.md, which the suite's own_pb writes, held none either and gains the line beside the four
- **Cause:** builder discovery
- **Reason:** Its arm asserts that a run authoring both halves passes the preflight, and the resolver would have refused it before that observation
- **Evidence:** tools/unattended/unattended.test.sh#own_pb
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-10
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
