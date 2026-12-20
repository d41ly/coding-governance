# TOOL-dGradedGrowth-3 deviation 1 — the line-break plant's handoff holds two lone carriage returns, since one does not red the arm

**Serves:** deviation TOOL-dGradedGrowth-3

- **Departs from:** `TOOL-dGradedGrowth-3@rev-1` [§4 The plants]
- **Hand-off:** spec-to-code
- **Before:** §4 and AC3 plant a handoff whose own first lines hold a lone carriage return, and say a file read with translated newlines puts the copy off by one, so the copy is graded.
- **After:** the planted head holds one lone carriage return on each of two lines, so a translated read is off by two and the copy is graded.
- **Cause:** builder discovery
- **Reason:** the handed range runs from a block's opening fence to its closing one, so at a shift of one the copy's line still falls on the shifted opening fence, inside the range, and the arm stays green over the broken read.
- **Evidence:** `tools/playbook/positional.py#derive_handed_lines`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-3
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
