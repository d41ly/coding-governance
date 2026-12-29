# DEPL-dShippedRelease-19 deviation 1246 — a commit holds a run where the job itself ran there, by an event that runs that commit's file

**Serves:** deviation DEPL-dShippedRelease-19

- **Departs from:** `DEPL-dShippedRelease-19@rev-8` [2 S6]
- **Hand-off:** spec-to-code
- **Before:** read_job_conclusion(row, sha) reads the job's conclusion, and the walk stops at the first commit holding a run.
- **After:** The job is found by its shown name in the workflow at that commit, a matrix green where each of its jobs is. A pull request's run and a skipped job are no run, and the walk goes on. A job that has not ended is NONE, and any conclusion but success is RED. The function takes the host it asks as a third argument.
- **Cause:** builder discovery
- **Reason:** A pull request's run judges a merge commit and not the commit it is listed under, and a skipped job judged nothing. Stopping at either would answer for a commit nobody tested.
- **Evidence:** `tools/integrations/ci_import.py#read_job_conclusion`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-19
- **Made-by:** lease-dShippedRelease
- **Origin:** written
