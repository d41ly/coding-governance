# TOOL-dQuickFold-3 deviation 2 — the roles README holds no agent-return passage for S5 to amend

**Serves:** deviation TOOL-dQuickFold-3

- **Departs from:** `TOOL-dQuickFold-3@rev-1` [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** S5 names the tools/roles/README.md paragraph on --framed-by and agent-return, each to say a SubagentHandback message counts as the last assistant text
- **After:** the README paragraph on --framed-by gains the hand-back rule and a new sentence on agent-return printing the same last, which the placement bind reads; the check-return passage names the hand-back too
- **Cause:** builder discovery
- **Reason:** at the pass base the README mentions agent-return nowhere (grep agent-return over tools/roles/README.md finds no line), so AC5 could hold only by adding the passage rather than amending one
- **Evidence:** tools/roles/README.md@afc634f2c:342
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dQuickFold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dQuickFold-3
- **Made-by:** lease-dQuickFold
