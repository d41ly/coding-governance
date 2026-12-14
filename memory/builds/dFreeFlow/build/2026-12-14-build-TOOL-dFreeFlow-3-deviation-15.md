# TOOL-dFreeFlow-3 deviation 15 — spec 3's rev-4 figures were re-pinned one per line without a rev bump

**Serves:** deviation TOOL-dFreeFlow-3

- **Departs from:** TOOL-dFreeFlow-3@rev-4 [§5 §9]
- **Hand-off:** spec-revised
- **Before:** §5 risks cited the role's 8965 and 9306 bytes under one PINNED parenthesis naming the closing review, and §9's rev-4 line restated the two figures
- **After:** each figure, and the old budget of 8660, carries its own PINNED path@blob:line citation on its own line, and §9's rev-4 line names no figure; no design change
- **Cause:** builder discovery
- **Reason:** unit 15's pass legs read the two figures as unpinned under the pinned-facts arm, and the main loop pinned them in place at b0faefd0 without moving the header off rev-4 or recording the edit, so the cutoff join read an unrecorded revision of a CLOSED spec
- **Evidence:** the routed-commits RANGE half over c9e179d5..cb7b7019 names TOOL-dFreeFlow-3@rev-4 at b0faefd0 as unrecorded; the pinned-facts leg is green over the re-pinned text
- **Risk:** editorial
- **Approver:** author, the main loop of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-15
- **Made-by:** lease-dFreeFlow
