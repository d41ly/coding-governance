# TOOL-aCountedHours-37 deviation 45 — the rule of the texts says when a red is fixed beside a pass in the same tree

**Serves:** deviation TOOL-aCountedHours-37

- **Departs from:** TOOL-aCountedHours-37@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the rule orders a red fixed before a dependent unit starts, and says no more about when
- **After:** one sentence more: while a pass is being built in the run's own tree, a red is fixed after that pass returns
- **Cause:** review finding
- **Reason:** closing review M5: the fix and the builder would share one index, and the fix commit could take in the builder's staged files
- **Evidence:** tools/workflows/unattended-unit.js and tools/memory-tree/BUILD-METHOD.template.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-37
- **Made-by:** lease-aCountedHours
- **Origin:** written
