# DEPL-dShippedRelease-117 deviation 1010 — the shape line is read whole at column one, and the last above the appendix is the one

**Serves:** deviation DEPL-dShippedRelease-117

- **Departs from:** `DEPL-dShippedRelease-117@rev-5` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 reads the count of a review-shape line at the synthesis stage, and says nothing of where that line stands or of several.
- **After:** read_shape_confirmed reads only a line that opens at column one as the harness renders it, and the last such line above the heading of the appendix. A quote in a sentence, a cell or a code span reads as none, and so does a line under that heading.
- **Cause:** builder discovery
- **Reason:** The tracked report of DEPL-dShippedRelease-108 quotes such lines in its findings. DEPL-dShippedRelease-138 S39 asks for this same rule, so that rule stands here already.
- **Evidence:** `tools/workflows/replay_scorer.py#read_shape_confirmed`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-117
- **Made-by:** lease-dShippedRelease
- **Origin:** written
