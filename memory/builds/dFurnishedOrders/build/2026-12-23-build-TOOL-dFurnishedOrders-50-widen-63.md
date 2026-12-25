# TOOL-dFurnishedOrders-50 widen 63 — spec-token-waivers widened

**Serves:** widen TOOL-dFurnishedOrders-50

- **Population:** spec-token-waivers
- **Keys:** `govkit selftest <- tools/workflows/unattended-build.template.js`, `spawn-guard self-test <- tools/workflows/unattended-build.template.js`, `govkit selftest <- skills/session-kickoff/manifest-check.sh`, `govkit selftest <- skills/session-kickoff/SKILL.md`, `spawn-guard self-test <- tools/workflows/reuse-scout.js`, `govkit selftest <- tools/workflows/README.md`
- **Reason:** TOOL-dFurnishedOrders-48 S17 and S18 put the paths an apply reads into the govkit selftest guard, and TOOL-dFurnishedOrders-50 lets the guards join read the workflows directory again; the live specs these rows hold are other builds', whose cure asks TOOL-dFurnishedOrders-68 and TOOL-dFurnishedOrders-69 name
- **Caused-by:** TOOL-dFurnishedOrders-50
