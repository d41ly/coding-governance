# TOOL-dIndexedDesign-36 deviation 545 — the role agent files that carry M6 re-render in the pass commit

**Serves:** deviation TOOL-dIndexedDesign-36

- **Departs from:** `TOOL-dIndexedDesign-36@rev-3` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** the change touches the method template and its one render, as if those two alone carried the sentence
- **After:** the role renderer re-renders the agent files that carry the M6 slice, and with them the spec writer file, whose cited template spans earlier units of this build had moved
- **Cause:** builder discovery
- **Reason:** the builder, reviewer, skeptic, synthesizer and tester agent files hold the M6 paragraph as a method slice, so each would keep the false sentence and the roles render leg would red on drift; the commit guard admits an agent file only while the whole render is fresh
- **Evidence:** `tools/roles/render_agents.py#main`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-36
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
