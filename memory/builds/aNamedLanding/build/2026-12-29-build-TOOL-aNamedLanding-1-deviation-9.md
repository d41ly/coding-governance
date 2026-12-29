# TOOL-aNamedLanding-1 deviation 9 — the notes hook's cache key holds the declared branch

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-3` [§4 The readers, §4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** no file of `tools/hooks/` is named, and the hook keeps the policy's answer under a key that holds the branch the remote's HEAD names
- **After:** `tools/hooks/annotations-read.js#readLandingRefs` names the tracking ref a declaration points at when the policy is read, the kept item stores it as `landing`, and its value joins the key. An item kept before this change holds no `landing` and is a miss. The page `help/annotations.md` says it
- **Cause:** review finding
- **Reason:** finding M1 of the closing review's round 1 report: the value is read at the declared branch, so a landing there left the key as it was and the old value was served
- **Evidence:** the declared-branch block of `tools/hooks/annotations-read.test.sh`, its last row red over 2569c1d0bf
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
