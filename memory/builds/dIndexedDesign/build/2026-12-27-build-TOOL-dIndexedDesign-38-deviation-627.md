# TOOL-dIndexedDesign-38 deviation 627 — a tag prints as an address, in brackets

**Serves:** deviation TOOL-dIndexedDesign-38

- **Departs from:** `TOOL-dIndexedDesign-38@rev-8` [§2 S19, §6 AC14]
- **Hand-off:** spec-to-code
- **Before:** print_score prints a tag after the colon with no brackets
- **After:** print_score keeps what TOOL-dIndexedDesign-9 landed: the tag in square brackets after the colon, and no section sign
- **Cause:** builder discovery
- **Reason:** the bracketed form is the address the scorer reads back, so a printed line can be handed to it; the bare tag names no section to that reader, and the self-test of TOOL-dIndexedDesign-9 holds the brackets
- **Evidence:** tools/workflows/review_replay.py#print_score
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-38
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
