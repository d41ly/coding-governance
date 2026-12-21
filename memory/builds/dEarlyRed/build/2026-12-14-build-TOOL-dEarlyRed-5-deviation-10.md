# TOOL-dEarlyRed-5 deviation 10 — the write verb prunes before it writes, so the write that creates the store leaves no stamp and AC4 holds

**Serves:** deviation TOOL-dEarlyRed-5

- **Departs from:** `TOOL-dEarlyRed-5@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** section 4 has write write its entries and then remove sha directories older than 30 days at most once a day by a pruned stamp, while AC4 writes once, ages that sha directory and expects the next write to remove it
- **After:** remove_aged runs before the entries are written and walks only a store that already exists, so the first write writes no stamp and the next write past the stamp gate removes the aged directory
- **Cause:** builder discovery
- **Reason:** pruning after the write stamps the store on its first write, so a second write the same day skips the prune and AC4 reds; the probe observed exactly that before the order moved
- **Evidence:** tools/run-gates/attr_cache.py#write_entries
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-5
- **Made-by:** lease-dEarlyRed
