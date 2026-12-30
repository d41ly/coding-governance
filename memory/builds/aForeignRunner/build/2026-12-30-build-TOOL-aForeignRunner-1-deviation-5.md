# TOOL-aForeignRunner-1 deviation 5 — the cause plants grade a claim, a card and a trailer

**Serves:** deviation TOOL-aForeignRunner-1

- **Departs from:** `TOOL-aForeignRunner-1@rev-1` [6]
- **Hand-off:** spec-to-code
- **Before:** two plants under three states: AC1 reads three causes not judged, one per class, a count of 3 under none and other, and three reds under own
- **After:** cause-not-local grades a cached claim beside the three and reads four not judged and a count of 4 under none, other and card, four reds and three orphans under own; card is a binding whose header holds no node line and whose card names the build's node; a third plant, cause-in-trailer, exits 0 with a count of 0 and no orphan in every state
- **Cause:** builder discovery
- **Reason:** the closing review found the header bound, the claim branch and the trailer read each breakable with every plant green
- **Evidence:** tools/memory-tree/record_causes.py#check_cause_plant
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aForeignRunner under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aForeignRunner-1
- **Made-by:** lease-aForeignRunner
- **Origin:** written
