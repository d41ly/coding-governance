# TOOL-dFurnishedOrders-18 deviation 834 — the command lines spell the script at its installed path

**Serves:** deviation TOOL-dFurnishedOrders-18

- **Departs from:** `TOOL-dFurnishedOrders-18@rev-7` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S2, S4 and S5 spell the show and bundle commands with this repository's own path to the playbook kit
- **After:** render_tag_command spells the path of the script resolve_kit_dir finds, relative to the root where it sits inside it, which prints the same text in this repository
- **Cause:** builder discovery
- **Reason:** An adopter may install the kits under another prefix, and a shipped file names no other kit's path
- **Evidence:** `tools/roles/handoff.py#render_tag_command`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-18
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
