# DEPL-dShippedRelease-78 deviation 1289 — the reader of an imported job stays its own

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S40, 6 AC30]
- **Hand-off:** spec-to-code
- **Before:** `read_job_conclusion` delegates to `read_remote_verdict` with the step and pin checks off.
- **After:** It stands as DEPL-dShippedRelease-19 built it, by its deviation 1246. Nothing was written here.
- **Cause:** builder discovery
- **Reason:** The verdict reader takes one push run and one job by its exact name. The import reads a matrix, a later run where one skipped the job, and the scheduled runs of a commit's own file, so a delegation loses each. Its rows are keyed by the commit too, so a run with no `head_sha` is none.
- **Evidence:** `tools/integrations/ci_import.py#read_job_runs`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
