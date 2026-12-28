# TOOL-dIndexedDesign-12 deviation 535 — the implements row admits a unit id too

**Serves:** deviation TOOL-dIndexedDesign-12

- **Departs from:** `TOOL-dIndexedDesign-12@rev-6` [S8]
- **Hand-off:** spec-to-code
- **Before:** S8 adds the class clause-id to the to of the implements row and no other, reading that row as already taking a unit id
- **After:** the row's to gains clause-id and family-id, and the plant's feature line also holds a unit id, which reds nothing
- **Cause:** builder discovery
- **Reason:** a unit id is of the class family-id and the row's word spec is registered nowhere, so the edge check refused implements=<unit id>, a form S2 admits and the format document tells an author to write
- **Evidence:** `tools/playbook/edge_grammar.py#check_edges`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-12
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
