# DEPL-dShippedRelease-119 deviation 1157 — the pin is held by the module, and the leg grades it after the plants

**Serves:** deviation DEPL-dShippedRelease-119

- **Departs from:** `DEPL-dShippedRelease-119@rev-4` [2 Scope S4 and S5]
- **Hand-off:** spec-to-code
- **Before:** The pin is a list in the spec, and only --selftest grades the plants.
- **After:** CENSUS_PINNED holds the files the spec lists, and a run with no argument grades the plants, then the census, and fails where a pinned file is not listed. A harness that joins later needs no row there.
- **Cause:** builder discovery
- **Reason:** No leg and no suite runs --selftest, and a list in a spec is compared with the census by nobody.
- **Evidence:** `tools/govkit/harness_census.py#CENSUS_PINNED`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-119
- **Made-by:** lease-dShippedRelease
- **Origin:** written
