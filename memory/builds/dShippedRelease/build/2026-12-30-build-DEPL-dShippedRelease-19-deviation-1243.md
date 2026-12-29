# DEPL-dShippedRelease-19 deviation 1243 — the plan prints one line a job, by its newest census, and a ruling that is not import stands

**Serves:** deviation DEPL-dShippedRelease-19

- **Departs from:** `DEPL-dShippedRelease-19@rev-8` [2 S1, S2]
- **Hand-off:** spec-to-code
- **Before:** plan prints one line per ci-job census record, and read_job_ruling returns the ruling of the one census record of the job.
- **After:** plan prints one line a job, by its newest census record. The ruling is read over every census record of the job, and where two builds ruled it differently the one that is not import stands.
- **Cause:** builder discovery
- **Reason:** A census at another commit files a second record of the same job, so a line a record would print the job twice with two states, and a ruling on the first record would not be found from the second.
- **Evidence:** `tools/integrations/ci_import.py#read_job_ruling`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-19
- **Made-by:** lease-dShippedRelease
- **Origin:** written
