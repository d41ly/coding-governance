# TOOL-dMendedShelf-9 deviation 17 — arm 36's extra fact is TOOL-dLinkedLibrary-2's reuse block, so the fixture's case moves, not handoff.py

**Serves:** deviation TOOL-dMendedShelf-9

- **Departs from:** `TOOL-dMendedShelf-9@rev-2` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** a count off 7 moves tools/roles/handoff.py; both counts at 7 with no nothing.md fact moves the fixture case
- **After:** F1 printed facts 8, heads 7, no nothing.md fact; the eighth is the task:reuse block's cmd fact, so arm 36's case counts the task family and wants 8 with task:reuse among the heads, and handoff.py is untouched
- **Cause:** builder discovery
- **Reason:** the render hands a block the fixture's reads line does not name on purpose: TOOL-dLinkedLibrary-2 S8 makes a named unit's reuse slot the task:reuse block of every role it is handed to, and handoff.py appends task:reuse? to reads for it; moving the render would undo a closed unit's recorded design, and the brief lets an arm move where a recorded unit changed the behaviour it pins
- **Evidence:** tools/roles/handoff.py#read_reuse_slot
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-9
- **Made-by:** lease-dMendedShelf
- **Origin:** written
