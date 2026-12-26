# DEPL-dShippedRelease-82 deviation 851 — the loop kit's README, its help page and the symbol map move with the flip

**Serves:** deviation DEPL-dShippedRelease-82

- **Departs from:** `DEPL-dShippedRelease-82@rev-3` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The files touched are deploy_items.py, deploy_fixture.py and the verbs guide with its template.
- **After:** `tools/loop/README.md` and `help/loop.md` state the flip and the line a late one prints, and `memory/map/generated/symbols.json` is rendered again.
- **Cause:** builder discovery
- **Reason:** Both pages describe the exemption and the output of the verb, which gains a line, so they would be stale. The symbol map is generated from the functions the unit adds.
- **Evidence:** `tools/loop/deploy_items.py#read_landing_rows`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-82
- **Made-by:** lease-dShippedRelease
- **Origin:** written
