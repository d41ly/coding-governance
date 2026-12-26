# TOOL-dIndexedDesign-6 deviation 554 — the agreement cutoff ships blank in this repository's conf

**Serves:** deviation TOOL-dIndexedDesign-6

- **Departs from:** `TOOL-dIndexedDesign-6@rev-5` [§2 S9]
- **Hand-off:** spec-to-code
- **Before:** S9, Migration and the readiness list say this repository's conf sets the cutoff strictly ahead of its corpus
- **After:** the key is blank in the conf, with its blank ledger row and widen record; only the fixture confs arm it, and TIER2_PATHS is set as S9 says
- **Cause:** builder discovery
- **Reason:** the spec's own Edges and Files touched, and TOOL-dIndexedDesign-40 S1 and S5, ask for the blank key, so the two statements of the spec cannot both hold
- **Evidence:** `memory/project/date-cutoffs.txt#SPEC_AGREEMENT_CUTOFF`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-6
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
