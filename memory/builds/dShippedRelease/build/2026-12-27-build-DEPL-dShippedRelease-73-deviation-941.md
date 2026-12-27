# DEPL-dShippedRelease-73 deviation 941 — the records landing that brings the report reads it in its own HEAD, and the later close at the advertised tip

**Serves:** deviation DEPL-dShippedRelease-73

- **Departs from:** `DEPL-dShippedRelease-73@rev-5` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2 passes a disposed value only when git cat-file finds the report at the advertised tip.
- **After:** check_close_due takes the commit the report is read in. run_deploy_close names none, so it is the tip advertised now. run_landing_records names HEAD, the commits it is about to land.
- **Cause:** builder discovery
- **Reason:** check_landing_review has two askers. At the landing of deploy.unlease the report is in the range and on no tip yet, so S2 as written holds the close that landing carries. HEAD is what the push puts on the default branch, through the lander, or nothing is.
- **Evidence:** `tools/loop/deploy_items.py#check_close_due`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-73
- **Made-by:** lease-dShippedRelease
- **Origin:** written
