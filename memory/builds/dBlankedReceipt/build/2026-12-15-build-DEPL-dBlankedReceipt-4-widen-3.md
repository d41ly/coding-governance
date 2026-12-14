# DEPL-dBlankedReceipt-4 widen 3 — spec-token-waivers widened

**Serves:** widen DEPL-dBlankedReceipt-4

- **Population:** spec-token-waivers
- **Keys:** `govkit selftest <- tools/unattended/`, `govkit selftest <- WIRE-INTO-PROJECT.md`, `govkit selftest <- tools/memory-tree/.memory-tree.conf.example`
- **Reason:** DEPL-dBlankedReceipt-4 widened the govkit selftest guard to every input its arms read, after these specs were written and closed in their own builds; their section 7 lists predate the guard, and a run does not rewrite another build's spec
- **Caused-by:** DEPL-dBlankedReceipt-4
