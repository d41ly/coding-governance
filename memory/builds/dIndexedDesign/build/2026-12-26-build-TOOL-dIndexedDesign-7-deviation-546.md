# TOOL-dIndexedDesign-7 deviation 546 — the trial dates its population from this unit's build commit

**Serves:** deviation TOOL-dIndexedDesign-7

- **Departs from:** `TOOL-dIndexedDesign-7@rev-5` [§4 The trial]
- **Hand-off:** spec-to-code
- **Before:** trial reads the CLOSED Tier-2 specs dated on or after the landing commit
- **After:** it reads those dated on or after this unit's first build commit, found by the rule M2 uses for every unit, and none while there is no such commit
- **Cause:** builder discovery
- **Reason:** no commit in history says of itself that it is the landing, a merge names the build and not the unit, and the pass commit is the first at which an author could write the fields
- **Evidence:** `memory/builds/dIndexedDesign/build/2026-12-26-build-TOOL-dIndexedDesign-7-spec-measure.py#derive_trial`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-7
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
