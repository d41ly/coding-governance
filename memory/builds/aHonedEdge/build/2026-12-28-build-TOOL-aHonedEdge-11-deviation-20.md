# TOOL-aHonedEdge-11 deviation 20 — scan_named takes an index of path ends

**Serves:** deviation TOOL-aHonedEdge-11

- **Departs from:** `TOOL-aHonedEdge-11@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** scan_named takes the tracked code files, and the inventory names ten functions
- **After:** it takes what derive_tails makes of them, an eleventh function that read_gates and check_unnamed share
- **Cause:** builder discovery
- **Reason:** the ends of 706 paths are looked up for each name of each file, and one index serves them all
- **Evidence:** tools/improve/prove.py#derive_tails
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-11
- **Made-by:** lease-aHonedEdge
- **Origin:** written
