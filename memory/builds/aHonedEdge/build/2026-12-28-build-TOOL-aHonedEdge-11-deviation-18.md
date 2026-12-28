# TOOL-aHonedEdge-11 deviation 18 — a fresh name with a literal of its own is a changed constant

**Serves:** deviation TOOL-aHonedEdge-11

- **Departs from:** `TOOL-aHonedEdge-11@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** a target the old text does not know is no change where it is a plain name that stands nowhere in the old text
- **After:** it is a change where its value holds a literal the old text lacks, and the target of a loop outside a function is compared as well
- **Cause:** builder discovery
- **Reason:** a new name such as cap = 901 would carry a looser limit past the rule; over the 42 trial commits this refuses none that the stated rule passes
- **Evidence:** tools/improve/prove.py#scan_constant
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-11
- **Made-by:** lease-aHonedEdge
- **Origin:** written
