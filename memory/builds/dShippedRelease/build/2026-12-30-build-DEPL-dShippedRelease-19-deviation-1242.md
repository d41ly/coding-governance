# DEPL-dShippedRelease-19 deviation 1242 — a job whose name is an expression is skipped by the plan

**Serves:** deviation DEPL-dShippedRelease-19

- **Departs from:** `DEPL-dShippedRelease-19@rev-8` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** A job is import where the four tests hold.
- **After:** One more test follows them. A job whose name key holds an expression reads skipped, its name is an expression, so no run of it can be found.
- **Cause:** builder discovery
- **Reason:** GitHub's answer names a job by its shown name and never by its id. Such a name cannot be known from the text, so the import would read NONE for good, the case AC9 refuses for a host with no reader.
- **Evidence:** `tools/integrations/ci_import.py#derive_skip`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-19
- **Made-by:** lease-dShippedRelease
- **Origin:** written
