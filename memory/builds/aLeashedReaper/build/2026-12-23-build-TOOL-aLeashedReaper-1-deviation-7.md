# TOOL-aLeashedReaper-1 deviation 7 — python3 joins the interpreter images, and a Windows interpreter that Git Bash started is still out of reach

**Serves:** deviation TOOL-aLeashedReaper-1

- **Departs from:** TOOL-aLeashedReaper-1@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the image is bash, sh, python or node, and deviation 2 named python3 as a limit
- **After:** python3 is among the images and its limit line is gone; a new limit line says that a Windows python or node that Git Bash started keeps the bash.exe it was forked from as a live Windows parent, so it is no candidate while that stands
- **Cause:** review finding
- **Reason:** the ruling names the script and not the interpreter; a live probe of this pass saw the forked bash.exe, which msys does not list, as the parent of a python3 and of a node leftover, and passing over that parent would widen the kill past what the brief states
- **Evidence:** tools/process-monitor/tether.py
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLeashedReaper that folds the closing review, under build.divergence proceed-recorded; the fix brief 2026-12-23-prompt-TOOL-aLeashedReaper-1-fix-brief orders it
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLeashedReaper-1
- **Supersedes:** 2026-12-23-build-TOOL-aLeashedReaper-1-deviation-2
- **Made-by:** owner
- **Origin:** written
