# TOOL-aSparedStart-2 deviation 2 — the packed-ref arm needs a loose branch beside it to go red

**Serves:** deviation TOOL-aSparedStart-2

- **Departs from:** `TOOL-aSparedStart-2@rev-1` [§6]
- **Hand-off:** spec-to-code
- **Before:** AC2 is red when readLandedRefs leaves out the packed value or the local branch, over a fixture whose refs are all of one remote or none
- **After:** the arm keeps one loose branch of a second remote, spare/main, beside the packed landed ref, and the kept-file assertion of TOOL-dLightToll-6 AC2 is what reds a dropped local branch
- **Cause:** builder discovery
- **Reason:** with either rule dropped the fixture of AC2 holds no branch, so readLandedRefs throws, nothing is kept and the policy answers correctly: AC2 stays green over both breaks, seen by a probe of the mutated hook
- **Evidence:** tools/hooks/annotations-read.js#readLandedRefs
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aSparedStart under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSparedStart-2
- **Made-by:** lease-aSparedStart
- **Origin:** written
