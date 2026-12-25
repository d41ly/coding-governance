# TOOL-aSingleRefusal-2 deviation 2 — the driver's one added line is measured from the blob this unit found

**Serves:** deviation TOOL-aSingleRefusal-2

- **Departs from:** TOOL-aSingleRefusal-2@rev-1 [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC6 reads the one added line with `git diff --stat e0f261ed -- tools/unattended/unattended.sh`
- **After:** it is read against 2199c446, where this build started, and whose copy of the driver is the blob ad830ba9 the spec's own citations name; that diff shows one insertion
- **Cause:** builder discovery
- **Reason:** six commits of the build aCountedHours changed the driver after e0f261ed and before this build started, so the diff the criterion names also shows their lines
- **Evidence:** `git log e0f261ed..2199c446 -- tools/unattended/unattended.sh`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSingleRefusal under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSingleRefusal-2
- **Made-by:** lease-aSingleRefusal
- **Origin:** written
