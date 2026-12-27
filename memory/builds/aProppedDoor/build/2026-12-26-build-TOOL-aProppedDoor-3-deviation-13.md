# TOOL-aProppedDoor-3 deviation 13 — the held opening renders the views again before it commits the run record

**Serves:** deviation TOOL-aProppedDoor-3

- **Departs from:** `TOOL-aProppedDoor-3@rev-1` [§4 The held opening]
- **Hand-off:** spec-to-code
- **Before:** the first step commits RUN.md, straight after the preflight.
- **After:** the generated views are rendered and staged first, and go into the same commit.
- **Cause:** builder discovery
- **Reason:** the build's README routes to a run record once there is one, so the commit would hold a view its own render does not give, which a repository whose hook only checks refuses.
- **Evidence:** `tools/unattended/unattended.sh#run_attended_hold`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
