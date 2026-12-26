# DEPL-dShippedRelease-12 widen 12 — shell-role widened

**Serves:** widen DEPL-dShippedRelease-12

- **Population:** shell-role
- **Keys:** `tools/push-main.sh`, `tools/push-main.test.sh`
- **Reason:** S4 to S7 ask the queue, lease the ticket into the push and write the outcome record from the lander's own EXIT trap, which only the lander's shell can do; units 72 and its fix pass add the deny-by-default stops and the suite rows that see them
- **Caused-by:** DEPL-dShippedRelease-12
