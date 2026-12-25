# TOOL-dTwinnedHeads-1 deviation 1 — Files touched omits memory/LIVE.md, whose generated row for the build the closing pass drops

**Serves:** deviation TOOL-dTwinnedHeads-1

- **Departs from:** `TOOL-dTwinnedHeads-1@rev-2` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists six product paths, the build README and the `build/` folder, and no other path under `memory/`.
- **After:** the pass also re-renders the generated `memory/LIVE.md`, which drops the row of a build whose every unit is CLOSED.
- **Cause:** builder discovery
- **Reason:** the row is generated from the spec status this pass sets, so leaving the file out would commit a stale index.
- **Evidence:** memory/LIVE.md@778ae88a:28
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dTwinnedHeads under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dTwinnedHeads-1
- **Made-by:** lease-dTwinnedHeads
- **Origin:** written
