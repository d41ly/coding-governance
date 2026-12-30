# DEPL-dShippedRelease-179 deviation 1507 — two files beyond the list, one of them a red of an earlier pass

**Serves:** deviation DEPL-dShippedRelease-179

- **Departs from:** `DEPL-dShippedRelease-179@rev-2` [4 Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** The list names four files and those generated of them.
- **After:** `tools/runtime/dispatch.js` is written too: the inner function that the leg `lexicon naming predicates` refuses is now `resolveReal`, and nothing else of that file moved. `memory/map/generated/symbols.json` is rendered again.
- **Cause:** builder discovery
- **Reason:** The brief hands this pass that red, because no open unit holds the file. The function was added by the fix pass of DEPL-dShippedRelease-24.
- **Evidence:** `tools/runtime/dispatch.js#checkFileHeld`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-179
- **Made-by:** lease-dShippedRelease
- **Origin:** written
