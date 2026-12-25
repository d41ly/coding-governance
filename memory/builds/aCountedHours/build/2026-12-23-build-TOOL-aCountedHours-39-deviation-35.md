# TOOL-aCountedHours-39 deviation 35 — the declare text of the hand-out names the suite of each New arm line

**Serves:** deviation TOOL-aCountedHours-39

- **Departs from:** TOOL-aCountedHours-39@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the spec says that --dispatch is told to declare the arm suites, and the hand-out named the Files touched alone
- **After:** the declare text asks for one --writes per suite its New arm lines name as well
- **Cause:** builder discovery
- **Reason:** a suite left undeclared by the unit in flight would not hold the next unit that names it
- **Evidence:** tools/workflows/unattended-build.template.js
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-39
- **Made-by:** lease-aCountedHours
- **Origin:** written
