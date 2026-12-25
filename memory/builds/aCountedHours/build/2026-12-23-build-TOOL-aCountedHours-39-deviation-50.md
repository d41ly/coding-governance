# TOOL-aCountedHours-39 deviation 50 — the recovery of a unit in flight names a pass that has no branch

**Serves:** deviation TOOL-aCountedHours-39

- **Departs from:** TOOL-aCountedHours-39@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** each return is merged by pass-tree.sh --merge when it comes, or taken away by --remove
- **After:** in the hand-out, both places of the verbs guide and the help page, a unit in flight with no pass branch, because it was built in the run's own tree or never started, is settled from that tree before it is dispatched again or deferred
- **Cause:** review finding
- **Reason:** closing review round 2, M2: a unit named alone may be built in the run's own tree, and a run sent to a branch that does not exist could dispatch again over what a dead builder left
- **Evidence:** tools/workflows/unattended-build.template.js and tools/unattended/VERBS.template.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-39
- **Made-by:** lease-aCountedHours
- **Origin:** written
