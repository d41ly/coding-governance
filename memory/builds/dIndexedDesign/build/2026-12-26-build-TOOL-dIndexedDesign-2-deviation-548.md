# TOOL-dIndexedDesign-2 deviation 548 — with no policy kit installed the overlap arm is off and says so

**Serves:** deviation TOOL-dIndexedDesign-2

- **Departs from:** `TOOL-dIndexedDesign-2@rev-6` [§4 The policy table]
- **Hand-off:** spec-to-code
- **Before:** a refused policy read is a refusal in S3, and the policy reader counts an install without the policy kit among its refusals
- **After:** where no policy kit resolves beside the checker the arm prints that it is off and grades nothing; a policy kit that refuses the key is still a refusal
- **Cause:** builder discovery
- **Reason:** the checker runs in an install with no policy kit, where its size join turns off by the same rule, and a refusal there would red every run
- **Evidence:** `tools/check-spec-tokens.py#scan_design_overlaps`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-2
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
