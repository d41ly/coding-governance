# DEPL-dShippedRelease-106 deviation 1307 — the census reads two more harnesses, and a shell file for one verb

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S8, S10, 6 AC4]
- **Hand-off:** spec-to-code
- **Before:** Section 4 pins the files the census lists, and the two added verbs are read in every file.
- **After:** The list is the one HEAD gives: `codex_targets.py` and `tools/playbook/fixtures/update_report.py` stand beside those named, each declared, and `adopt-run-gates.test.sh` declares itself already. A shell file is read for `apply` alone, since the lander runs `update` on gov's own tree and is no harness.
- **Cause:** builder discovery
- **Reason:** Later units added harnesses. Reading `update` in shell would red the lander until DEPL-dShippedRelease-125 names the files that are no harness.
- **Evidence:** `tools/govkit/harness_census.py#CENSUS_VERBS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
