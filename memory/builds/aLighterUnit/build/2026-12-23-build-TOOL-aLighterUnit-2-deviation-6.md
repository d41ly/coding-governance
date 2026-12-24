# TOOL-aLighterUnit-2 deviation 6 — the symbol map is rendered again

**Serves:** deviation TOOL-aLighterUnit-2

- **Departs from:** TOOL-aLighterUnit-2@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched does not list the generated symbol map
- **After:** the pass commits memory/map/generated/symbols.json too
- **Cause:** builder discovery
- **Reason:** the map lists every function, and this unit adds new ones
- **Evidence:** memory/map/generated/symbols.json
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-2
- **Origin:** written
