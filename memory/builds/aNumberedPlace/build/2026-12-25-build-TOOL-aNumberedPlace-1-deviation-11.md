# TOOL-aNumberedPlace-1 deviation 11 — row 116 is removed, and no arm compares the operator page with the lander

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the new arms are rows 92 to 102, and deviations 7 and 10 add 103 to 116 with a floor of 223
- **After:** row 116 is removed, so the rows of this unit are 92 to 115 and the floor is 222. Row 105 has one more run, with an own live place 2 and a place 1 that does not come. The list of what the block does not check names the text of the operator page
- **Cause:** review finding
- **Reason:** the review of round 3 found that an edit to the page alone skips the leg that ran row 116, and proposed a wider guard. The main loop chose the removal: no other line of the lander is compared with its page, and a plain bar holds the leg whatever its guard says. The spec asks for no such row, so none of its criteria loses its check
- **Evidence:** tools/push-main.test.sh; memory/builds/aNumberedPlace/prompts/2026-12-25-prompt-TOOL-aNumberedPlace-1-fix-3.md, item M1
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
