# TOOL-aCountedHours-31 deviation 19 — the Set-Content row holds variables where the criterion names a file

**Serves:** deviation TOOL-aCountedHours-31

- **Departs from:** `TOOL-aCountedHours-31@rev-1` [6. Acceptance criteria / AC1]
- **Hand-off:** spec-to-code
- **Before:** the suite's near-miss list takes the commands of AC1, Set-Content to a.md with a plain value among them
- **After:** the suite row writes a variable path and a value opening with a variable; the criterion's own command was run by the pass's probe of checkFrameCaller
- **Cause:** builder discovery
- **Reason:** the shell-write arm places both operands of the plain form, so a role agent's row prints the allowance witness and its stderr is not empty
- **Evidence:** tools/hooks/scratch-guard.test.sh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-31
- **Made-by:** lease-aCountedHours
- **Origin:** written
