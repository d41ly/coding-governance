# TOOL-dIndexedDesign-5 deviation 571 — the judge's prompt and answer

**Serves:** deviation TOOL-dIndexedDesign-5

- **Departs from:** `TOOL-dIndexedDesign-5@rev-6` [§2 S4]
- **Hand-off:** spec-to-code
- **Before:** S4 gives the judge the labelled answers and the harness the label key, and names no prompt text and no answer shape
- **After:** The judge answers one JSON object keyed by label, a score and a reason each, returned as judged beside arms and labelKey, and no manifest comes back with a judge
- **Cause:** builder discovery
- **Reason:** A judge with no stated shape returns nothing a caller can read, and the manifest's instance is a scorer's name
- **Evidence:** tools/workflows/experiment.template.js#renderCaseBlock
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-5
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
