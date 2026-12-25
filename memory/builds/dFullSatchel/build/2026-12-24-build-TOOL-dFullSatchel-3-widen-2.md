# TOOL-dFullSatchel-3 widen 2 — shell-role widened

**Serves:** widen TOOL-dFullSatchel-3

- **Population:** shell-role
- **Keys:** `tools/roles/spawn-guard.test.sh`, `tools/roles/adopt-roles.test.sh`, `tools/unattended/check-pass-order.test.sh`, `tools/unattended/check-unattended.test.sh`, `tools/unattended/unattended.test.sh`
- **Reason:** each suite gains one check that its copy of the policy kit holds presets.py and no kit.toml, so a copy that leaves a module out or keeps the descriptor reds beside the copy
- **Caused-by:** TOOL-dFullSatchel-3
