# TOOL-dSteadyHold-1 deviation 3 — AC3 is owed to TOOL-dSteadyHold-2, which is unbuilt at this pass, and two S4 arms trace to the same defect

**Serves:** deviation TOOL-dSteadyHold-1

- **Departs from:** `TOOL-dSteadyHold-1@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC3 is observed by this unit, and S4 lists missing exact line: exit=0 and the checks 17-19 NOT resolved arm as arms of their own to reproduce and fix
- **After:** no scaffold arm is edited: AC3 is owed until TOOL-dSteadyHold-2 lands, and the exit=0 arm over the readersclosed tree and the NOT resolved arm over the young-invariant tree are classed with S3, each rendering before its first commit
- **Cause:** builder discovery
- **Reason:** TOOL-dSteadyHold-2 is OPEN at this pass while this unit consumes from it, and a direct gen_build_index.py --write in a fresh repository with no commit printed build-index: library views refused · HEAD names no commit in this repository, exit 1, writing no memory/LIVE.md
- **Evidence:** tools/memory-tree/library_views.py#read_armed_views
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-1
- **Made-by:** lease-dSteadyHold
- **Origin:** written
