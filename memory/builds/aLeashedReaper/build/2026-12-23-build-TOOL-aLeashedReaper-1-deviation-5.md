# TOOL-aLeashedReaper-1 deviation 5 — a pass-leg run has five minutes to start its first leg, not two

**Serves:** deviation TOOL-aLeashedReaper-1

- **Departs from:** TOOL-aLeashedReaper-1@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** PASS_START_LIMIT_SECONDS is 120, the two minutes the owner ruled on 2026-12-22
- **After:** PASS_START_LIMIT_SECONDS is 300, the owner's answer of 2026-12-23, and the help page says five minutes
- **Cause:** owner ruling
- **Reason:** 3 of that day's 8 healthy runs needed 121 to 162 s to their first leg and would have been ended as stuck (PINNED 2026-12-23, node a)
- **Evidence:** memory/builds/aLeashedReaper/prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-fix-brief.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aLeashedReaper that folds the closing review, under build.divergence proceed-recorded; the fix brief 2026-12-23-prompt-TOOL-aLeashedReaper-1-fix-brief orders it
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLeashedReaper-1
- **Made-by:** owner
- **Origin:** written
