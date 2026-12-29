# DEPL-dShippedRelease-29 deviation 1192 — lost-change stands after attended and before held-edits, and both items route it

**Serves:** deviation DEPL-dShippedRelease-29

- **Departs from:** `DEPL-dShippedRelease-29@rev-4` [2 S6]
- **Hand-off:** spec-to-code
- **Before:** KIT_WALK_OUTCOMES gains lost-change, routed to end, and the item named is item.kits.update.
- **After:** It is read after downgrade-refused, stale-edge, step-failed and attended, and ahead of held-edits, no-target and applied. It is a word where a finding stands beside it too, and the line then says both. item.kits.install has the route as well, since an install over a standing one puts a deleted leg back, at its own exit.
- **Cause:** builder discovery
- **Reason:** The first two are words of a run that wrote nothing. A failed step means that the run is not over, and attended goes on to the owner's own item, so a word that ends the program may not come before either. The other three lost nothing. An arm of the deployer's suite holds both items to the one set.
- **Evidence:** `tools/govkit/kit_walk.py#derive_walk_words`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-29
- **Made-by:** lease-dShippedRelease
- **Origin:** written
