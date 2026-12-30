# DEPL-dShippedRelease-78 deviation 1388 — the trust order of a moved hook is written ahead of the first upgrade step, and settled at the end

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-27@rev-9` [2 S9]
- **Hand-off:** spec-to-code
- **Before:** `update` derives the moved hooks once, near its end, and writes one row for them.
- **After:** It writes the order before it saves the new hashes, by `write_early_order`. At its end `write_final_order` keeps that row, or takes it out by its id and puts back what it replaced.
- **Cause:** builder discovery
- **Reason:** A run that died between the save and the end left the new hashes and no order, and the next one saw no hook move.
- **Evidence:** `tools/govkit/codex_targets.py#write_final_order`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
