# TOOL-aProppedDoor-2 deviation 7 — two stops of the opening that the spec does not name

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-1` [§4 The steps]
- **Hand-off:** spec-to-code
- **Before:** check 122 refuses a missing README, a record that is not finished, no index generator and an anchor that cannot authorize; an index with unmerged paths fails at step 3.
- **After:** it also refuses while a merge is unfinished, and where HEAD holds the build's RUN.md and the tree does not.
- **Cause:** builder discovery
- **Reason:** a commit made then would conclude somebody's merge, or take away the record of a run that nobody read, and neither is an opening.
- **Evidence:** `tools/unattended/unattended.sh#write_opening_commit`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-2
- **Made-by:** lease-aProppedDoor
- **Origin:** written
