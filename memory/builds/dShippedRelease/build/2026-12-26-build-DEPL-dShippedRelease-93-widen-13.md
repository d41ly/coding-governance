# DEPL-dShippedRelease-93 widen 13 — shell-role widened

**Serves:** widen DEPL-dShippedRelease-93

- **Population:** shell-role
- **Keys:** `tools/push-main.sh`, `tools/push-main.test.sh`
- **Reason:** S2 writes the landed exit row from the lander's own EXIT trap, between the outcome record and the ticket drop, which only the lander's shell can do; the row's rules are Python in deploy_items.py, and the suite's new rows call its fixture
- **Caused-by:** DEPL-dShippedRelease-93
