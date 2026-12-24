# TOOL-aNarrowedTick-2 deviation 4 — the reader goes back past its window for the first error of a long stop

**Serves:** deviation TOOL-aNarrowedTick-2

- **Departs from:** `TOOL-aNarrowedTick-2@rev-1` [4. Design / The stop]
- **Hand-off:** spec-to-code
- **Before:** the walk ends at the start of the last 1 MiB, and an episode longer than that changes its key and raises a second item
- **After:** where the window holds errors and no normal reply, read_session_stop reads a window twice as long, again and again, until it meets the reply or the start of the file; a window with no assistant record still reads not read
- **Cause:** external
- **Reason:** M1 of the closing review's round 1: the key moved with every later error of a long stop, so one stop raised many items, against S2
- **Evidence:** tools/runtime/owner_items.py#read_session_stop
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aNarrowedTick under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNarrowedTick-2
- **Made-by:** owner
- **Origin:** written
