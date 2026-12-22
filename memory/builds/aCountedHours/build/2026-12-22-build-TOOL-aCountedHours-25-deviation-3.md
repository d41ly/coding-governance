# TOOL-aCountedHours-25 deviation 3 — the outside-allowance text names the file the allowance was read from

**Serves:** deviation TOOL-aCountedHours-25

- **Departs from:** `TOOL-aCountedHours-25@rev-1` [4. Design / The texts]
- **Hand-off:** spec-to-code
- **Before:** the hooks kit's texts change only where they spell the render command
- **After:** the outside-allowance refusal's list also reads the file its allowance was read from and the marker its prompt opens with, where it read the work order's first record and the marker it opens with
- **Cause:** builder discovery
- **Reason:** for a pointer prompt the from value is the prompt file, so the old words would call a prompt file a transcript record
- **Evidence:** tools/hooks/instructions.toml#unit.hooks.scratch-guard.shell-write.outside-allowance.refused
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-25
- **Made-by:** lease-aCountedHours
- **Origin:** written
