# TOOL-dIndexedDesign-8 deviation 606 — no lexicon cell grades a command-line flag

**Serves:** deviation TOOL-dIndexedDesign-8

- **Departs from:** `TOOL-dIndexedDesign-8@rev-7` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the Inventory has --decompose and --decompose-fixture asked of the lexicon under the cell cli.flag
- **After:** the four functions and the witness reader were asked under py.function and satisfy it; the two flags were asked and the lexicon answers that it has no such surface
- **Cause:** builder discovery
- **Reason:** the lexicon's closed set of surfaces is function, type, file and constant
- **Evidence:** `tools/lexicon/lexicon.py`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-8
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
