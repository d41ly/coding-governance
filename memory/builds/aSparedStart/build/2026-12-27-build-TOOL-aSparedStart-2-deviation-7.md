# TOOL-aSparedStart-2 deviation 7 — a call removes only the started item it wrote

**Serves:** deviation TOOL-aSparedStart-2

- **Departs from:** `TOOL-aSparedStart-2@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the Data model of §4 gives the started item the fields key, files, local and started, and §4 says that nothing removes it
- **After:** the started item also holds pid, between local and started, and after a sound value that was not kept readGrammar removes the file only where its text is the started item this call wrote
- **Cause:** builder discovery
- **Reason:** finding M1 of the build's round 2 diff review: the removal that the first fix pass added looked at no content, so a call whose key moved deleted the answer or the hold another call had written since
- **Evidence:** tools/hooks/annotations-read.js#readGrammar
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aSparedStart under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSparedStart-2
- **Made-by:** lease-aSparedStart
- **Origin:** written
