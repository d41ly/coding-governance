# TOOL-aProppedDoor-2 deviation 6 — whether the run has finished is asked once the branch stands

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-1` [§4 The steps]
- **Hand-off:** spec-to-code
- **Before:** step 1 refuses a record that is not finished, before step 2 may cut the branch.
- **After:** the record is read after the branch is cut and before the tree is judged, and a refusal there gives the branch back.
- **Cause:** builder discovery
- **Reason:** a branch cut from the advertised tip can hold a newer record than the stale default branch it was cut on, and the older copy of a landed build reads as a run in progress.
- **Evidence:** `tools/unattended/unattended.sh#write_opening_commit`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-2
- **Made-by:** lease-aProppedDoor
- **Origin:** written
