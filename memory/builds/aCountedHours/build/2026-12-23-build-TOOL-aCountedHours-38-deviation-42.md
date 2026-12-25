# TOOL-aCountedHours-38 deviation 42 — the merge's remedy says that the rebased commit is checked again

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the remedy is to rebase the pass's branch and merge again with --from the new fork point
- **After:** the remedy adds that the pass legs start again with the new --base and --at, and that the verdict on the old commit is disregarded
- **Cause:** review finding
- **Reason:** closing review M6: the rebase makes a new commit, and the legs had graded only the old one
- **Evidence:** tools/unattended/pass-tree.sh and help/parallel-passes.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
