# DEPL-dShippedRelease-50 deviation 821 — a README with no unit row is no spec run, and the rows are read at HEAD

**Serves:** deviation DEPL-dShippedRelease-50

- **Departs from:** `DEPL-dShippedRelease-50@rev-4` [2, S3]
- **Hand-off:** spec-to-code
- **Before:** `test_spec_run_landing` is true when every row of the landing build's own region reads DEFERRED, with no answer for a region of no rows and no revision named.
- **After:** it is true where the region at HEAD holds at least one row and every row reads DEFERRED.
- **Cause:** builder discovery
- **Reason:** every row of none is true by vacuity and would exempt a build whose README lists no unit, and HEAD is the commit that lands, where the working tree is not.
- **Evidence:** `tools/loop/deploy_items.py#test_spec_run_landing`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-50
- **Made-by:** lease-dShippedRelease
- **Origin:** written
