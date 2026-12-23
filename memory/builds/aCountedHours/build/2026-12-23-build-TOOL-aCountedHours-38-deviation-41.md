# TOOL-aCountedHours-38 deviation 41 — the predicate ignores letter case where the clone does

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** each test is overlaps over the two spellings as written, and a git spawn happens only in the third test
- **After:** each test folds both sides where core.ignorecase is true, which one git config read per process answers, and a read that fails folds
- **Cause:** review finding
- **Reason:** closing review H1: on a file system that ignores case, two spellings of one new file were answered as two files
- **Evidence:** tools/unattended/lib-unattended.sh, check_held_overlap
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
