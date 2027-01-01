# TOOL-dIndexedDesign-5 deviation 565 — the fan-out check does not admit a wave over cases

**Serves:** deviation TOOL-dIndexedDesign-5

- **Departs from:** `TOOL-dIndexedDesign-5@rev-6` [§4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** The evidence says check-verifier-fanout.js admits a wave through the one marked bounded loop
- **After:** Every spawn goes through runSpawn, one agent call the check reads, and the file's head says the check does not see that helper's call sites
- **Cause:** builder discovery
- **Reason:** Rule 2 of the check also refuses an agent call mapped over a list it cannot size, and an experiment's list is its cases, so no direct spelling of S3 passes it; the count is the committed table's and the width is held by boundedParallel
- **Evidence:** tools/workflows/check-verifier-fanout.js#fanoutFindings
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-5
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
