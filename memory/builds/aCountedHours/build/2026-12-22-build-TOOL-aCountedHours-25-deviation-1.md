# TOOL-aCountedHours-25 deviation 1 — the allowance reader trims a pointer prompt's blank ends before it reads line one

**Serves:** deviation TOOL-aCountedHours-25

- **Departs from:** `TOOL-aCountedHours-25@rev-1` [4. Design / The allowance]
- **Hand-off:** spec-to-code
- **Before:** the file's section is read when the prompt's first line is its one marker line
- **After:** the first line is read after the prompt's blank ends are trimmed, and the returned marker comes from that same line, so a full prompt led by a blank line also returns its marker where base returned an empty one
- **Cause:** builder discovery
- **Reason:** AC3 has the spawn guard admit a pointer prompt with blank ends, and read literally such a prompt would answer why, leaving a role's shell writes to its class alone, which AC7 names as the red
- **Evidence:** tools/hooks/scratch-guard.js#readWorkOrderAllowance
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-25
- **Made-by:** lease-aCountedHours
- **Origin:** written
