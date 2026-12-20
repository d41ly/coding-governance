# TOOL-dLightToll-2 deviation 3 — the unguarded payload parse sits three lines below the pinned line

**Serves:** deviation TOOL-dLightToll-2

- **Departs from:** `TOOL-dLightToll-2@rev-1` [4. Design, What the code does today]
- **Hand-off:** spec-to-code
- **Before:** A stored payload goes straight to json.loads at tools/memory-tree/tree_lib.py@960458c6:1432
- **After:** the guard went on the json.loads call itself, which is line 1435 of that blob; line 1432 is the loop head above it
- **Cause:** builder discovery
- **Reason:** the pin names the loop and not the call; the behaviour the row states is the one the code had
- **Evidence:** `tools/memory-tree/tree_lib.py@960458c6:1435`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-2
- **Made-by:** owner
- **Origin:** written
