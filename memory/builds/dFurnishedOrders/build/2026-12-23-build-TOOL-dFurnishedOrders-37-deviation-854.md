# TOOL-dFurnishedOrders-37 deviation 854 — a malformed subject-reads is a hook failure in the answered-call suite

**Serves:** deviation TOOL-dFurnishedOrders-37

- **Departs from:** `TOOL-dFurnishedOrders-37@rev-8` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The files touched name no answered-calls.test.sh, whose unit 23 cases refuse a read under a string or a mixed subject-reads
- **After:** Those cases expect the recorded hook failure a broken index gives, and the case with no such key still expects the refusal
- **Cause:** builder discovery
- **Reason:** answered-calls.js loads the index through loadRoleIndex, so grading the key there turns a malformed value into a broken index for that hook too
- **Evidence:** `tools/hooks/scratch-guard.js#loadRoleIndex`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-37
- **Made-by:** owner
- **Origin:** written
