# DEPL-dShippedRelease-102 deviation 1127 — a harness is declared by the value it sets, and a page runner does not fill an empty census

**Serves:** deviation DEPL-dShippedRelease-102

- **Departs from:** `DEPL-dShippedRelease-102@rev-3` [2 Scope S2]
- **Hand-off:** spec-to-code
- **Before:** Each listed file that does not assign GOVKIT_INSTALL_FROM fails, and a population of zero is a finding.
- **After:** The assignment has to give any-commit, by a keyword, a mapping key or an assignment. The population that may not be empty is the files found by reading, without the ones listed by name.
- **Cause:** builder discovery
- **Reason:** Another value is refused as well, a docstring that names the variable declares nothing, and a file listed by name would hide a reading that found none.
- **Evidence:** `tools/govkit/harness_census.py#check_declared`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-102
- **Made-by:** lease-dShippedRelease
- **Origin:** written
