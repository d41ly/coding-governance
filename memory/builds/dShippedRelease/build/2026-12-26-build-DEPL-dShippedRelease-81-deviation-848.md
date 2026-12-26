# DEPL-dShippedRelease-81 deviation 848 — the loop kit's README and the generated symbol map move with the entry's key

**Serves:** deviation DEPL-dShippedRelease-81

- **Departs from:** `DEPL-dShippedRelease-81@rev-3` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The files touched are tools/loop/deploy_items.py and help/loop.md.
- **After:** `tools/loop/README.md` states the new key, the skip that reads it and the one rule, and `memory/map/generated/symbols.json` is rendered again.
- **Cause:** builder discovery
- **Reason:** The README lists the keys of a queue entry and the parent clause this unit supersedes, so it would state both wrongly. The symbol map is generated from the functions the unit adds.
- **Evidence:** `tools/loop/deploy_items.py#write_queue_entry`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-81
- **Made-by:** lease-dShippedRelease
- **Origin:** written
