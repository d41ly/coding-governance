# TOOL-aHonedLegs-5 widen 1 — shell-role widened

**Serves:** widen TOOL-aHonedLegs-5

- **Population:** shell-role
- **Keys:** `tools/playbook/adopt-playbook.sh`
- **Reason:** init_plant_rows and the two-step run_plant_rows start a table's fixture children concurrently and replace the layer loop; the owner resolved F1 of the spec as a widen on 2026-12-03
- **Caused-by:** TOOL-aHonedLegs-5
