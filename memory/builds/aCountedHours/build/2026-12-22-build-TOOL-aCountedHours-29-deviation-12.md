# TOOL-aCountedHours-29 deviation 12 — one more returned field, one more nested body and the suite's own helper

**Serves:** deviation TOOL-aCountedHours-29

- **Departs from:** `TOOL-aCountedHours-29@rev-1` [4. Design / Inventory]
- **Hand-off:** spec-to-code
- **Before:** readAgentPrompt returns the prompt and its source, a shell body option below the first level yields an entry, and the inventory names no suite helper
- **After:** readAgentPrompt also returns the prompt's first line, an env -S body below the first level yields an entry too, and the suite holds SG26_FORMS, SG26_NEAR and run_writer
- **Cause:** builder discovery
- **Reason:** the first line is read by two callers and one expression keeps them alike, both body options end in the same branch, and the helper spares thirteen rows their transcript fields
- **Evidence:** tools/hooks/scratch-guard.js#readAgentPrompt
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-29
- **Made-by:** lease-aCountedHours
- **Origin:** written
