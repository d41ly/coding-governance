# TOOL-dFurnishedOrders-5 deviation 624 — the brief line's text lives in instruction units, not in the harness template

**Serves:** deviation TOOL-dFurnishedOrders-5

- **Departs from:** `TOOL-dFurnishedOrders-5@rev-5` [design]
- **Hand-off:** spec-to-code
- **Before:** S5 and the files-touched list place the prompt text in tier2-review.template.js, at lines 1114 to 1164, and the renderer's read at lines 541 to 564.
- **After:** the cold line is the unit unit.harness.tier2-review.verifier-cold.p1 in tools/workflows/instructions.toml, selected by a section of the playbook kit's harness-prompt template and rendered into the PROMPTS region; the cited lines have moved.
- **Cause:** builder discovery
- **Reason:** TOOL-dWellOiledMachine-968 moved every prompt text into units after the spec's base, and a hand edit of the region is overwritten by the next render.
- **Evidence:** `tools/playbook/render_playbook.py#run_messages_scope`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-5
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
