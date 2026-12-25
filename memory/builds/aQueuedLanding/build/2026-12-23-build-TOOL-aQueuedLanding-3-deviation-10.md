# TOOL-aQueuedLanding-3 deviation 10 — two arms change with the tree check, F7o's fixture and F7l's staged break

**Serves:** deviation TOOL-aQueuedLanding-3

- **Departs from:** TOOL-aQueuedLanding-3@rev-1 [5. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC9's merge commit adds a file outside every build folder, and AC6 is red when the rule runs before the folder read
- **After:** F7o makes the plain merge with no added file, and F7l is red when the folder read is removed
- **Cause:** review finding
- **Reason:** the tree check refuses both of the old shapes by itself, so F7o with its added file would stay green with condition 2 removed, and F7l stays green with the rule placed first
- **Evidence:** tools/push-main.test.sh, the arms F7l and F7o
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-3
- **Made-by:** owner
- **Origin:** written
