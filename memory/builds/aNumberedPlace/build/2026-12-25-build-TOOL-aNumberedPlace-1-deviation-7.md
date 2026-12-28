# TOOL-aNumberedPlace-1 deviation 7 — nine more rows, 103 to 111, and two longer ones

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the new arms are rows 92 to 102, and `FLOOR_ASSERTIONS` rises by eleven
- **After:** rows 103 to 111 are added for the closing review and the floor rises by nine more, to 218. Row 87 also reads the places, and row 93 also reads the hint of exit 6. The fixture's `git` stub sources `on-place` before a push of a place
- **Cause:** review finding
- **Reason:** the review found behaviour with no row that could fail
- **Evidence:** tools/push-main.test.sh; each row was seen red over the lander at 2f2e70435d or over a staged break, and green over this one (DERIVED from the builder's scratch run)
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
