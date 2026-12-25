# TOOL-aNumberedPlace-1 deviation 6 — AC12 is observed by three commands, each failing on the page before the unit

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** the second command of AC12 gives three patterns to one `grep`, which one match satisfies, and `older` matches inside `holder`
- **After:** three commands joined with `&&`: `grep -q 'refs/gov/landing-place/' help/landing.md`, `grep -q 'A place lives 15 minutes' help/landing.md` and `grep -q 'lander older than this order' help/landing.md`
- **Cause:** review finding
- **Reason:** the single command already succeeds on the page at 465b13c464, so its exit status shows nothing about this unit
- **Evidence:** help/landing.md; each of the three exits 1 on the page at 465b13c464 and 0 on the page of this pass (DERIVED from the builder's run)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
