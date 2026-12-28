# TOOL-aHonedEdge-10 deviation 15 — the walk of .git does not enter a link to a folder

**Serves:** deviation TOOL-aHonedEdge-10

- **Departs from:** `TOOL-aHonedEdge-10@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** scan_copy keeps its walk of .git
- **After:** a link to a folder counts as one file of .git and the walk stops there, with a direct arm in check_runs
- **Cause:** builder discovery
- **Reason:** os.walk enters a Windows junction, so a file behind one read as a fresh file of .git and would be removed from the place the link names
- **Evidence:** tools/improve/prove.py#scan_copy
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-10
- **Made-by:** lease-aHonedEdge
- **Origin:** written
