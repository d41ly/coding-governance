# TOOL-dLightToll-3 deviation 5 — read_policy_value's docstring still says every caller passes a literal key

**Serves:** deviation TOOL-dLightToll-3

- **Departs from:** `TOOL-dLightToll-3@rev-1` [3. Non-goals (OUT)]
- **Hand-off:** spec-to-code
- **Before:** S2 passes the three slug keys to read_policy_value by a loop name, and section 3 allows no edit to that function
- **After:** the call is built as S2 says and read_policy_value is untouched, so the last sentence of its docstring, each caller passes the key as a literal first argument, no longer holds for id_grammar.py; a comment at the call says how the scan finds the keys
- **Cause:** builder discovery
- **Reason:** no spec section names the docstring, and its sentence goes false the moment the loop passes a name
- **Evidence:** `tools/memory-tree/tree_lib.py#read_policy_value`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-3
- **Made-by:** owner
- **Origin:** written
