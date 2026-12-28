# TOOL-aHonedEdge-11 deviation 17 — a CI workflow judges and still names gate files

**Serves:** deviation TOOL-aHonedEdge-11

- **Departs from:** `TOOL-aHonedEdge-11@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the text of a file under .github/ is read, and a judging file that no unheld leg runs names nothing
- **After:** only a judging code file names nothing; a file under .github/ names what its text names
- **Cause:** builder discovery
- **Reason:** under the new judging rule each file under .github/ judges, so the two sentences together would never read one
- **Evidence:** tools/improve/prove.py#read_gates
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-11
- **Made-by:** lease-aHonedEdge
- **Origin:** written
