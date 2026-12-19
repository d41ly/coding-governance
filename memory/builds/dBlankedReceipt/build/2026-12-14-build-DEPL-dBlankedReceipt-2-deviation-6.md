# DEPL-dBlankedReceipt-2 deviation 6 — the rendered unattended guides carry the version marker too

**Serves:** deviation DEPL-dBlankedReceipt-2

- **Departs from:** `DEPL-dBlankedReceipt-2@rev-2` [4. Design, Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** files touched names the unattended kit's own carriers under tools/unattended and .claude/skills/unattended/SKILL.md for the version move
- **After:** the five renders under memory/guides (PLAYBOOK-TEMPLATE.md and UNATTENDED-ASKS, -PROTOCOL, -STOPS, -VERBS) also move unattended@1.146 to 1.147, declared in a widened dispatch
- **Cause:** builder discovery
- **Reason:** S10 moves every carrier of each version; those renders are the kit's own templates rendered into this tree and carry the marker on their first line, and the last unattended mint moved them with the templates
- **Evidence:** memory/guides/UNATTENDED-ASKS.md@4d601151:1
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-2
- **Made-by:** lease-dBlankedReceipt
