# TOOL-dIndexedDesign-2 deviation 553 — the kickoff manifest is re-stamped in the pass commit

**Serves:** deviation TOOL-dIndexedDesign-2

- **Departs from:** `TOOL-dIndexedDesign-2@rev-6` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files touched name the hygiene gate and no manifest stamp
- **After:** the audit line of the kickoff manifest moves with it; its claims on the hygiene gate were read again and none names the edge verbs, so its body stands
- **Cause:** builder discovery
- **Reason:** the manifest watches the hygiene gate, so the commit hook refuses a commit that stages the gate without the stamp
- **Evidence:** `skills/session-kickoff/manifest-check.sh#blockstamp`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-2
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
