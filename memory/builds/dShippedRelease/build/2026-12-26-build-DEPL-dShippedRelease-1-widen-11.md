# DEPL-dShippedRelease-1 widen 11 — shell-role widened

**Serves:** widen DEPL-dShippedRelease-1

- **Population:** shell-role
- **Keys:** `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`
- **Reason:** S2, S6 and S7 put the landing record's two write verbs in the driver, beside the claims writer they call, and S12 adds its parity row; the record's rules and rendering are Python in deploy_items.py
- **Caused-by:** DEPL-dShippedRelease-1
