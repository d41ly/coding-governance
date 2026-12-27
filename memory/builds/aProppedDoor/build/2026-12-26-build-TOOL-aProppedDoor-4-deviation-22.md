# TOOL-aProppedDoor-4 deviation 22 — check 18 says why a kickoff may not run first in the new words

**Serves:** deviation TOOL-aProppedDoor-4

- **Departs from:** `TOOL-aProppedDoor-4@rev-1` [§4 Check 12]
- **Hand-off:** spec-to-code
- **Before:** S6 rewords the messages of check 12 alone, while the design takes the old reason out of the slug path.
- **After:** the comment and the message of check 18, with the arm that quotes it, say that a kickoff invoked first opens the build itself, or stops at its card where no run can open.
- **Cause:** builder discovery
- **Reason:** check 18 refused with the reason the slug path loses here, that a kickoff invoked first halts, and that is now true only where no run can open.
- **Evidence:** `tools/unattended/check-unattended.sh#fail`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-4
- **Made-by:** lease-aProppedDoor
- **Origin:** written
