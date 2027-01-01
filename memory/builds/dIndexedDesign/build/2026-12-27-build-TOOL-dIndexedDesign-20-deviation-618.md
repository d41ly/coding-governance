# TOOL-dIndexedDesign-20 deviation 618 — no lexicon cell grades a command-line flag

**Serves:** deviation TOOL-dIndexedDesign-20

- **Departs from:** `TOOL-dIndexedDesign-20@rev-6` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the Inventory has nine flags asked of the lexicon under the cell cli.flag
- **After:** every function and the one type were asked under py.function and py.type and satisfy them; the flags have no such surface to ask
- **Cause:** builder discovery
- **Reason:** the lexicon declares no cli surface
- **Evidence:** `tools/lexicon/lexicon.py`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-20
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
