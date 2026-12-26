# TOOL-dIndexedDesign-36 deviation 546 — the kickoff manifest is re-stamped in the pass commit

**Serves:** deviation TOOL-dIndexedDesign-36

- **Departs from:** `TOOL-dIndexedDesign-36@rev-3` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files touched are the method template and its render, with no manifest stamp
- **After:** the audit line of the kickoff manifest moves with them; its orientation claims were read again and none names the refusal set, so its body stands
- **Cause:** builder discovery
- **Reason:** the manifest watches the rendered build method, so the commit hook refuses a commit that stages the render without the stamp
- **Evidence:** `skills/session-kickoff/manifest-check.sh#blockstamp`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-36
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
