# DEPL-dShippedRelease-119 deviation 1158 — two listed files are neither pinned nor added by this build

**Serves:** deviation DEPL-dShippedRelease-119

- **Departs from:** `DEPL-dShippedRelease-119@rev-4` [6 AC2]
- **Hand-off:** spec-to-code
- **Before:** Every line beyond the pin names a harness a unit of this build added.
- **After:** Two lines name older files: the page runner tools/govkit/docs_leg.py, listed by name, and the shell suite tools/run-gates/adopt-run-gates.test.sh, found by the shell reading. Both read declared, and the pin holds neither.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-102 reads shell files for apply and lists the page runner by name, which this spec puts outside its predicate.
- **Evidence:** `tools/govkit/harness_census.py#CENSUS_PAGE_RUNNERS`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-119
- **Made-by:** lease-dShippedRelease
- **Origin:** written
