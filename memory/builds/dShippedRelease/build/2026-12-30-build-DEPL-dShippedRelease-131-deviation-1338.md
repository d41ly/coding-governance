# DEPL-dShippedRelease-131 deviation 1338 — a report with a range over a refused pin

**Serves:** deviation DEPL-dShippedRelease-131

- **Departs from:** `DEPL-dShippedRelease-131@rev-4` [4 The refused pin, by report]
- **Hand-off:** spec-to-code
- **Before:** A pair of ends on a refused pin is false, as a report with none that is not admitted is.
- **After:** It raises the pin's own refusal, so the close holds on `pin refused` and the disposal prints why, exit 2. A report that states none and is not admitted is false: `report states none` at the disposal and `forged · landing` at the close.
- **Cause:** builder discovery
- **Reason:** Nobody here can compare the pair, so an honest report of the node that landed the commit is not to read as forged. That no writer writes the other is what makes it forged.
- **Evidence:** `tools/loop/deploy_items.py#test_range_names_landing`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-131
- **Made-by:** lease-dShippedRelease
- **Origin:** written
