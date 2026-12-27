# TOOL-dIndexedDesign-8 deviation 608 — the policy mirror moves with the catalogue's summary

**Serves:** deviation TOOL-dIndexedDesign-8

- **Departs from:** `TOOL-dIndexedDesign-8@rev-7` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** the mirror holds values and not summaries, so it does not move
- **After:** the mirror is rendered again, its keys unchanged and its catalogue blob id moved, in a second commit of the pass, with the agent files whose render also reads a revision
- **Cause:** builder discovery
- **Reason:** the mirror names the blob of the catalogue it was rendered from, and it and the agent render both read the committed revision
- **Evidence:** `.governance/policy.json#catalogue_blob`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-8
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
