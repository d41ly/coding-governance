# TOOL-aLeashedReaper-1 deviation 10 — a leftover is past its limit only once its leg's timeout is gone too

**Serves:** deviation TOOL-aLeashedReaper-1

- **Departs from:** TOOL-aLeashedReaper-1@rev-2 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** part 4 proves condition (c) by the clock alone: now is later than the record's start plus its limit
- **After:** a candidate that meets every condition is still left, with the reason `its leg still runs`, while its group's id is an msys pid of the same listing
- **Cause:** review finding
- **Reason:** `timeout` starts after the recorded start and then grants a grace, so a passed clock can meet a leg that still runs, and a helper of it that lost its parent would be ended; `timeout` leads the leg's group, so its pid in the listing answers without a guessed margin
- **Evidence:** tools/process-monitor/tether.py
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aLeashedReaper that takes the second review's items, under build.divergence proceed-recorded; the fix brief 2026-12-24-prompt-TOOL-aLeashedReaper-1-fix-brief orders it
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aLeashedReaper-1
- **Made-by:** owner
- **Origin:** written
