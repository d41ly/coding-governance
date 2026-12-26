# TOOL-dIndexedDesign-14 deviation 580 — the replay's population outgrew the cost the spec states

**Serves:** deviation TOOL-dIndexedDesign-14

- **Departs from:** `TOOL-dIndexedDesign-14@rev-7` [§5]
- **Hand-off:** spec-to-code
- **Before:** The replay is about 94 agents, two reruns over about 47 cases
- **After:** The population is every review that meets S2's three conditions at the pass's base, so the replay is two reruns over the count the instrument's `write` prints, and the help page says to run it in slices
- **Cause:** builder discovery
- **Reason:** S2 has `write` derive the population at the build's HEAD, and closed reviews with a `classes` column have multiplied since the figure was pinned; cutting the set would be a sample nobody pre-registered
- **Evidence:** memory/builds/dIndexedDesign/build/2026-12-26-build-TOOL-dIndexedDesign-14-replay-corpus.py#derive_cases
- **Risk:** breaking
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-14
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
