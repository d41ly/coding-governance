# TOOL-aProppedDoor-4 deviation 23 — the suite holds two kickoff engine fixtures

**Serves:** deviation TOOL-aProppedDoor-4

- **Departs from:** `TOOL-aProppedDoor-4@rev-1` [§4 Check 12]
- **Hand-off:** spec-to-code
- **Before:** The three engine fixtures of the suite gain the name --open-build.
- **After:** both fixtures gain it: the one the check 18 arms stage, and the one the check 12 arms commit.
- **Cause:** builder discovery
- **Reason:** the suite writes an engine in two places, and every other arm of check 12 edits the second one.
- **Evidence:** `tools/unattended/check-unattended.test.sh#kick_engine`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-4
- **Made-by:** lease-aProppedDoor
- **Origin:** written
