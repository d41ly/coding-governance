# TOOL-dIndexedDesign-3 deviation 599 — AC1's arm is staged by another break

**Serves:** deviation TOOL-dIndexedDesign-3

- **Departs from:** `TOOL-dIndexedDesign-3@rev-7` [§7]
- **Hand-off:** spec-to-code
- **Before:** the New arm line stages AC1 to AC3 by read_design_review dropping its --rev and its refusal arm
- **After:** AC1's arm is staged by read_design_review handing --rev=HEAD and by derive_conf_rev printing BASE for a run-branch; the dropped --rev stages AC2 and the dropped refusal arm AC3
- **Cause:** builder discovery
- **Reason:** with no --rev the read takes the landed revision, which a policy file on the run's branch alone never reaches, so AC1's arm stays green under the break the line names
- **Evidence:** tools/unattended/unattended.test.sh#_d3_pol
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-3
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
