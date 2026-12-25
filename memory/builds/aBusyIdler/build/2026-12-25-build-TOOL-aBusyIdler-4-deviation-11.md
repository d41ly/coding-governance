# TOOL-aBusyIdler-4 deviation 11 — the comment states a general condition where S3 and AC4 ask for one shape

**Serves:** deviation TOOL-aBusyIdler-4

- **Departs from:** `TOOL-aBusyIdler-4@rev-4` [2. Scope, S3; 5. Acceptance criteria, AC4]
- **Hand-off:** spec-to-code
- **Before:** the comment says on which merges the answer still differs from a walk from HEAD, and names the merge shape below the table as the difference that is left
- **After:** the comment says that the walks can differ wherever the path has more than one add or a merge joins a line that lacks it; that merge is the first of three shapes it names, and it calls no list complete
- **Cause:** review finding
- **Reason:** item 5 of the closing review, round 1: the claim of one remaining difference is false
- **Evidence:** `tools/unattended/lib-unattended.sh`
- **Risk:** editorial
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-4
- **Made-by:** owner
- **Origin:** written
