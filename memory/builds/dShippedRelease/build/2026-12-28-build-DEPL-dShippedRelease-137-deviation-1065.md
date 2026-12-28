# DEPL-dShippedRelease-137 deviation 1065 — a landed case that passed a row under a blank line now refuses it

**Serves:** deviation DEPL-dShippedRelease-137

- **Departs from:** `DEPL-dShippedRelease-137@rev-4` [4 Supersedes, 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The spec names unit 116 and unit 115 as superseded, and one new case for the fixture.
- **After:** The entry of check_count_reads that held such a report to a count of 2 now holds it to a refusal, under a new name.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-85 landed that entry with the row left out of the count, which is what S2 ends.
- **Evidence:** `tools/loop/deploy_fixture.py#check_count_reads`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-137
- **Made-by:** lease-dShippedRelease
- **Origin:** written
