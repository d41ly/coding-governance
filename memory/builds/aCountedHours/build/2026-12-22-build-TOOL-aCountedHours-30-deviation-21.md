# TOOL-aCountedHours-30 deviation 21 — the role text refuses a stale spec only where the drift block was handed

**Serves:** deviation TOOL-aCountedHours-30

- **Departs from:** `TOOL-aCountedHours-30@rev-2` [4. Design / The role text]
- **Hand-off:** spec-to-code
- **Before:** the bullet opens with the condition, where handed, and orders the refusal in a sentence of its own that does not repeat it
- **After:** the bullet puts the refusal under the handed block, and says that with no block a stale spec is framed too and noted in `added`
- **Cause:** design defect
- **Reason:** in the live trial of AC5 the prompt writer was handed no block, found the deletion in the history itself, and refused the framing for the role that repairs the spec
- **Evidence:** tools/roles/agents/gov-prompt-writer.agent.md
- **Risk:** editorial
- **Approver:** owner, the ruling of 2026-12-22 that a repair of a just-built unit is a fix pass with a record and no spec
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-30
- **Made-by:** lease-aCountedHours
- **Origin:** written
