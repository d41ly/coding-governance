# TOOL-aHonedEdge-14 deviation 27 — two more limits stand on the pages

**Serves:** deviation TOOL-aHonedEdge-14

- **Departs from:** `TOOL-aHonedEdge-14@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** What the pages say lists what the check on constants does not see
- **After:** the three pages also name one of Python's own names in place of another, and the local name, parameter or argument a number is given to
- **Cause:** builder discovery
- **Reason:** scan_constant answers None for except KeyError made except Exception, for low = 5 made high = 5 and for g(n, 5) made g(5, n), and no line of the list covers them
- **Evidence:** tools/improve/prove.py#scan_constant
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-14
- **Made-by:** owner
- **Origin:** written
