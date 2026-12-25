# TOOL-aCountedHours-38 deviation 30 — the shipped conf example said that any write beside a sibling reds the close

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names no conf file
- **After:** the comment on UNDECLARED_WRITE_BUDGET in the example says that a write to a held path reds the close
- **Cause:** builder discovery
- **Reason:** an adopter reads the budget there first, and the old sentence contradicts what check 23 now counts
- **Evidence:** tools/unattended/.unattended.conf.example
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
