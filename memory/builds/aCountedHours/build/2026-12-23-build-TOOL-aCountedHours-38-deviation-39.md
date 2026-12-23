# TOOL-aCountedHours-38 deviation 39 — a git read that fails refuses, or counts the write as held

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the design says nothing about a git read that fails at the commit, the merge or the close
- **After:** the commit check and the merge refuse and name the read that failed, and check 23 counts each of the pass's undeclared paths as held, with the words history could not be read
- **Cause:** review finding
- **Reason:** closing review M2: each status was discarded, and an empty answer said that nothing was held
- **Evidence:** tools/unattended/unattended.sh, tools/unattended/pass-tree.sh and tools/unattended/check-unattended.sh
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
