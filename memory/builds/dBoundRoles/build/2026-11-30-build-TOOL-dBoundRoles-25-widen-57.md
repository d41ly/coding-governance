# TOOL-dBoundRoles-25 widen 57 — spec-token-waivers widened

**Serves:** widen TOOL-dBoundRoles-25

- **Population:** spec-token-waivers
- **Keys:** `spawn-guard self-test <- tools/workflows/unattended-build.template.js`, `spawn-guard self-test <- tools/workflows/reuse-scout.js`
- **Reason:** TOOL-dBoundRoles-25 moved the spawn guard into the roles pack and its spawn-guard self-test leg's guard gained the workflow harnesses, which three earlier live specs' Files touched name with no such leg on their Gates line; landed on main unwidened when dBoundRoles' landing skipped the pre-push bar
- **Caused-by:** TOOL-dBoundRoles-25
