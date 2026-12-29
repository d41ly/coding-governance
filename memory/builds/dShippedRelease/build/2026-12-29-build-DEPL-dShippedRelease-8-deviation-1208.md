# DEPL-dShippedRelease-8 deviation 1208 — a row of the pins is asked for its use only beside a workflow

**Serves:** deviation DEPL-dShippedRelease-8

- **Departs from:** `DEPL-dShippedRelease-8@rev-8` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** Every row that no template and no workflow file uses is a finding, whatever the call.
- **After:** The use of a row is graded only where a `--workflow` is given, and the line `row use — not graded · no --workflow` says so elsewhere.
- **Cause:** builder discovery
- **Reason:** The artifact action is used by gov's own workflow alone, so the shipped leg would be red at every project that holds the kit. DEPL-dShippedRelease-54 scopes it so.
- **Evidence:** `tools/integrations/ci/ci_emit.py#check_rows_used`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-8
- **Made-by:** lease-dShippedRelease
- **Origin:** written
