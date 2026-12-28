# TOOL-aProppedDoor-2 deviation 8 — the tree is given back to the state before the branch was cut, by moving HEAD as a ref

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-1` [§4 Putting it back]
- **Hand-off:** spec-to-code
- **Before:** the tree as found is taken after step 2, and the verb switches back and then deletes the branch it cut.
- **After:** the tree as found is taken before the cut, HEAD is moved back as a ref, and one read-tree then gives the tree of the branch the verb started on.
- **Cause:** builder discovery
- **Reason:** a switch back carries or drops an edit that the new branch happened to share, so the tree could come back changed.
- **Evidence:** `tools/unattended/unattended.sh#remove_opening_writes`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-2
- **Made-by:** lease-aProppedDoor
- **Origin:** written
