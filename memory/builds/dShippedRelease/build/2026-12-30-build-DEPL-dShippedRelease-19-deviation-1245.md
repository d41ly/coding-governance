# DEPL-dShippedRelease-19 deviation 1245 — the row and the leg are named by the job's id folded to a tag segment

**Serves:** deviation DEPL-dShippedRelease-19

- **Departs from:** `DEPL-dShippedRelease-19@rev-8` [2 S4, S5]
- **Hand-off:** spec-to-code
- **Before:** The row's name is the job, and the tag is leg.adopter.ci- and the job.
- **After:** The name is the job's id in lower case with each run of other characters one hyphen. Two jobs that fold to one name are refused at the second import, which names the first. A name that several workflows hold is asked for whole, as the workflow, a hash and the id.
- **Cause:** builder discovery
- **Reason:** A GitHub job id may hold capitals and underscores, which neither a tag segment nor an adapter's name may.
- **Evidence:** `tools/integrations/ci_import.py#derive_import_name`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-19
- **Made-by:** lease-dShippedRelease
- **Origin:** written
