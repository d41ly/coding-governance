# TOOL-aCountedHours-39 deviation 33 — every open key holds its paths, and not the current key alone

**Serves:** deviation TOOL-aCountedHours-39

- **Departs from:** TOOL-aCountedHours-39@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the rows compared are those of the units in flight, read with read_open_passes and its current argument
- **After:** one read_open_passes call without that argument gives every open key; a unit is in flight by its last key, and every open key holds its paths
- **Cause:** builder discovery
- **Reason:** --dispatch compares every open key, so a path an older key still holds would have been named and then refused
- **Evidence:** tools/unattended/unattended.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-39
- **Made-by:** lease-aCountedHours
- **Origin:** written
