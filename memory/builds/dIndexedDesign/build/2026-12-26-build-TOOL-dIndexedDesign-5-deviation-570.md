# TOOL-dIndexedDesign-5 deviation 570 — a planted truth key cannot reach a prompt

**Serves:** deviation TOOL-dIndexedDesign-5

- **Departs from:** `TOOL-dIndexedDesign-5@rev-6` [§7]
- **Hand-off:** spec-to-code
- **Before:** The first new arm's failing case is a planted truth key reaching a prompt, staged by dropping the key refusal
- **After:** The arm reds on that staging because the run then spawns; the value still reaches no prompt
- **Cause:** builder discovery
- **Reason:** The harness renders a case's input alone, so the refusal is a second defence and not the only one
- **Evidence:** tools/workflows/experiment.template.js#renderCaseBlock
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-5
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
