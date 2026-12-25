# TOOL-aNumberedPlace-1 deviation 10 — five more rows, 112 to 116, and one row that asserts another hint

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the new arms are rows 92 to 102, and deviation 7 adds 103 to 111 with a floor of 218
- **After:** rows 112 to 116 are added for the second round of the closing review and the floor is 223. Row 105 requires the new hint and refuses the old one. The comment over the block points at a search for the rows that use the stub `git`
- **Cause:** review finding
- **Reason:** the review found one fault and two rules with no row that could fail
- **Evidence:** tools/push-main.test.sh; rows 112 to 115 were each seen red over a staged break, 116 over the page at 82a3ee0ca4, and all green over this commit (DERIVED from the builder's scratch run)
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
