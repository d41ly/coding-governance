# TOOL-aHonedEdge-2 deviation 6 — an operating system error in one command is not read

**Serves:** deviation TOOL-aHonedEdge-2

- **Departs from:** `TOOL-aHonedEdge-2@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** a Refused raised while one command is measured is that command's not read, and no other error is named
- **After:** an OSError is treated the same, with the same reason and its detail on stderr
- **Cause:** builder discovery
- **Reason:** a locked file in a copy would otherwise end the command and drop each reading already taken, which the spec's class one-unreadable-item-voids-the-batch-verdict forbids
- **Evidence:** tools/improve/measure.py#measure_files
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-2
- **Made-by:** lease-aHonedEdge
- **Origin:** written
