# TOOL-aStraightErrand-1 deviation 3 — the harness prompt template changes, outside the files-touched list

**Serves:** deviation TOOL-aStraightErrand-1

- **Departs from:** TOOL-aStraightErrand-1@rev-2 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names fourteen paths, and a slot the new words no longer carry leaves the `renderHarnessPrompt` call
- **After:** `tools/playbook/templates/harness-prompt.template.md` drops the `slug` and `role` slots of `craft-recorded` as well
- **Cause:** builder discovery
- **Reason:** The template declares each slot, and a declared slot the call gives no value throws, so the call alone would have stopped every typed builder
- **Evidence:** tools/playbook/templates/harness-prompt.template.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-1
- **Made-by:** lease-aStraightErrand
- **Origin:** written
