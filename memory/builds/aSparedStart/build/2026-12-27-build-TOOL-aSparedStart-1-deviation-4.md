# TOOL-aSparedStart-1 deviation 4 — the fix pass moves the breaker fixture and the runtime self-test, which the spec's files touched omit

**Serves:** deviation TOOL-aSparedStart-1

- **Departs from:** `TOOL-aSparedStart-1@rev-1` [Files touched]
- **Hand-off:** spec-to-code
- **Before:** seven paths are listed, and the arms are in dispatch.test.sh and settings-merge.py alone
- **After:** tools/runtime/breaker.py and tools/runtime/selftest.py move too: the fixture's breaker row carries the fragment's needs-env, read from the scratch copy, the plant wrong-env turns its AC4 red, and the self-test's plant loop runs it and takes only a failed AC line as red
- **Cause:** builder discovery
- **Reason:** finding H1 of the closing review's round 1: the fixture left out the field that ships, so a wrong variable name there would admit an ended act's calls with every suite green
- **Evidence:** `tools/runtime/breaker.py#build_world`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aSparedStart under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSparedStart-1
- **Made-by:** lease-aSparedStart
- **Origin:** written
