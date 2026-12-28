# TOOL-dIndexedDesign-7 deviation 545 — a fields finding prints the checker's own hit line too

**Serves:** deviation TOOL-dIndexedDesign-7

- **Departs from:** `TOOL-dIndexedDesign-7@rev-5` [§4 The check]
- **Hand-off:** spec-to-code
- **Before:** each finding prints one line, spec-tokens: fields, the path, the field and the finding
- **After:** each finding prints that line and the hit line every other join prints, the spec path, [fields] and a token holding the path, so a waiver row reaches it
- **Cause:** builder discovery
- **Reason:** the dispatcher admits a red only when it counts every hit by the house line, so a fields finding in another build would have held every dispatch
- **Evidence:** `tools/unattended/unattended.sh#check_spec_token_hits`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-7
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
