# DEPL-dShippedRelease-19 deviation 1241 — a job of a host with no reader is refused ahead of the test table

**Serves:** deviation DEPL-dShippedRelease-19

- **Departs from:** `DEPL-dShippedRelease-19@rev-8` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The four tests run in the order refusal, ruling, check_test_job, host.
- **After:** The host is tested before check_test_job. A job of GitLab or Azure that is ruled import reads host not registered.
- **Cause:** builder discovery
- **Reason:** The text of such a job is no block of a GitHub workflow, so read_job_lines gives it no line and the order as written prints not a test job, which AC9 does not admit.
- **Evidence:** `tools/integrations/ci_import.py#derive_skip`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-19
- **Made-by:** lease-dShippedRelease
- **Origin:** written
