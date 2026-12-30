# DEPL-dShippedRelease-24 widen 86 — shell-role widened

**Serves:** widen DEPL-dShippedRelease-24

- **Population:** shell-role
- **Keys:** `tools/check-wiring.test.sh`
- **Reason:** the reader of --check-guards counts an exit of 1 with no line of its own as not graded, and its suite drives that and the two branches no arm reached
- **Caused-by:** DEPL-dShippedRelease-24
