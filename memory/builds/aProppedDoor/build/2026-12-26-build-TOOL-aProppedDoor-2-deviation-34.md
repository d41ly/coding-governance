# TOOL-aProppedDoor-2 deviation 34 — a stopped opening sets an edit aside for the switch back, and a failed render has named what it wrote

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-2` [§4 Putting it back]
- **Hand-off:** spec-to-code
- **Before:** a stop puts the tree, the index and the branch back as they were found, whatever the uncommitted work is.
- **After:** a file staged as the new branch holds it and then edited further has its bytes kept, stands as its index entry for the plain switch back, and gets them again after it, whatever the switch answered. The generator prints each line of --write --blobs just before the write or the removal it names, so a render that stops part way leaves no file the driver cannot tell for its own.
- **Cause:** builder discovery
- **Reason:** items 2 and 6 of round 2: git refused the switch back over such an edit and the user stayed on the new branch, and a render that raised after its first write had named nothing, so its views were left and blamed on another process.
- **Evidence:** tools/unattended/unattended.sh#remove_opening_writes
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
