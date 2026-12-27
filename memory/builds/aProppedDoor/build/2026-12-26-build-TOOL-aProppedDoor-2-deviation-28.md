# TOOL-aProppedDoor-2 deviation 28 — a stopped opening gives back only what the verb wrote, step by step, and leaves the new branch with a plain switch

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-2` [§4 Putting it back]
- **Hand-off:** spec-to-code
- **Before:** a stop moves HEAD back as a ref, reads the tree as found over the worktree with read-tree --reset -u, copies the saved index back and deletes the branch by force; a switch is not used.
- **After:** the verb lists each path it wrote with the blob it wrote and the blob before, gives a path back only while it holds the written bytes, puts back the index saved right after the cut, leaves with a plain git switch, puts back the index saved at the start under git's own lock, and deletes the branch by update-ref with the commit it was cut at. A staged change the new branch holds too is written again from the saved index, since a switch drops it. Where HEAD or the branch moved, nothing goes back and the last line says so.
- **Cause:** builder discovery
- **Reason:** items 1 and 2 of round 1: the read-tree step deleted a file that was ignored as the verb started, and wrote over an edit another process saved while it ran; the forced delete took a second session's commit.
- **Evidence:** tools/unattended/unattended.sh#remove_opening_writes
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-2
- **Made-by:** lease-aProppedDoor
- **Origin:** written
