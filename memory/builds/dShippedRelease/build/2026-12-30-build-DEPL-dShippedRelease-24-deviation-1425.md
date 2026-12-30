# DEPL-dShippedRelease-24 deviation 1425 — a guard whose hook lies outside its repository is refused, and passed over where a machine holds one

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-7` [2 S4 and S9]
- **Hand-off:** spec-to-code
- **Before:** A guard whose hook file is absent is skipped by name, and a managed row runs where its hook file exists.
- **After:** `--install-guards` and `--check-guards` exit 2 and name the fragment whose hook path is not canonical inside the repository, or is a link out of it. The dispatcher passes over a managed row whose script, or the program beside it, lies outside the project, with the line it has for a file that is not there.
- **Cause:** builder discovery
- **Reason:** The closing review's M1: such a row is machine-wide, so one repository's file ran in every sibling checkout.
- **Evidence:** `tools/settings-merge.py#derive_guard_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
