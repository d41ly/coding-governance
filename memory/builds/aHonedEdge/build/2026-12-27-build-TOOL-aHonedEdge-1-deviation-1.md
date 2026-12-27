# TOOL-aHonedEdge-1 deviation 1 — a reading carries its count of children not Python

**Serves:** deviation TOOL-aHonedEdge-1

- **Departs from:** `TOOL-aHonedEdge-1@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the import table lists nine keys of a run_command reading and not_counted is none of them, while AC10 reads not_counted from run_command
- **After:** an observed reading carries a tenth key, not_counted, and measure_commit takes the largest over the new runs
- **Cause:** builder discovery
- **Reason:** AC10 cannot be observed without the key, and unit 2 needs the same figure for one run
- **Evidence:** tools/improve/prove.py#run_command
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-1
- **Made-by:** lease-aHonedEdge
- **Origin:** written
