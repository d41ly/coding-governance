# TOOL-aGoodNeighbour-1 deviation 3 — the status line closes the ask, which the spec had left to the main loop

**Serves:** deviation TOOL-aGoodNeighbour-1

- **Departs from:** TOOL-aGoodNeighbour-1@rev-2 [§3]
- **Hand-off:** spec-revised
- **Before:** the spec hands the closing of the ask TOOL-aProppedDoor-14 to the main loop, and its status line closes nothing.
- **After:** the status line, at rev-3, closes TOOL-aProppedDoor-14.
- **Cause:** external
- **Reason:** the build that filed the ask reached main before this one landed, so the ask could be closed, and a closes verb on the spec is the one way that writes nothing in that build's own folder.
- **Evidence:** the merge ac8e44a3 of origin/main at 70f36a4f, which carries the ask, and commit 52a878cb, which moved the header.
- **Risk:** editorial
- **Approver:** author, the main loop of aGoodNeighbour under build.divergence proceed-recorded
- **Follow-through:** ask TOOL-aProppedDoor-14
- **Caused-by:** TOOL-aGoodNeighbour-1
