# TOOL-aLighterUnit-2 deviation 7 — the pass carries the record of the red fix before it

**Serves:** deviation TOOL-aLighterUnit-2

- **Departs from:** TOOL-aLighterUnit-2@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched does not list the red-fix record of the commit c78ab45c
- **After:** the pass commits that record too, its text as the main loop left it, untracked
- **Cause:** builder discovery
- **Reason:** check 31 of the commit hook refuses every commit while a red-fix commit has no tracked record
- **Evidence:** memory/builds/aLighterUnit/build/2026-12-23-build-TOOL-aLighterUnit-1-red-fix-1.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-2
- **Origin:** written
