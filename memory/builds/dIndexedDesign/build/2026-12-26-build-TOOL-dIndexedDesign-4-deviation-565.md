# TOOL-dIndexedDesign-4 deviation 565 — the probe cutoff ships blank in this repository's conf

**Serves:** deviation TOOL-dIndexedDesign-4

- **Departs from:** `TOOL-dIndexedDesign-4@rev-5` [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** S5, Migration and Rollout say the landing sets the key to the day after the newest spec date on any ref
- **After:** the key is blank in the conf, with its blank ledger row and widen record; only the fixture confs arm it
- **Cause:** builder discovery
- **Reason:** the Edges and Files touched of the same spec, and TOOL-dIndexedDesign-40 S3 and S5, ask for the blank key, so the two statements cannot both hold
- **Evidence:** `memory/project/date-cutoffs.txt#SPEC10_PROBE_CUTOFF`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-4
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
