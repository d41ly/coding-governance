# TOOL-aProppedDoor-2 deviation 38 — a stopped opening moves the entry of a further edited path aside, and not the bytes read through its name

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-3` [§4 Putting it back]
- **Hand-off:** spec-to-code
- **Before:** a file staged as the new branch holds it and then edited further has its bytes kept, stands as its index entry for the switch, and gets its bytes again whatever the switch answered.
- **After:** the entry itself is moved into the scratch directory, a link, a folder or a file with its mode, and moved back after the switch, whatever it answered. A path whose folder is now a link or a file is not set aside, since its name leads elsewhere, and the switch refuses it.
- **Cause:** builder discovery
- **Reason:** items 1 and 6 of round 3: bytes written back through a name overwrote the target of a staged link and lost a link, a mode and a folder, and an entry moved through a linked folder would leave another folder of the user.
- **Evidence:** tools/unattended/unattended.sh#remove_opening_writes
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
