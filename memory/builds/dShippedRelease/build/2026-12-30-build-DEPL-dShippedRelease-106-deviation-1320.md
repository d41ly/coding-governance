# DEPL-dShippedRelease-106 deviation 1320 — the stamp of a bar is the lander's, and an absent one raises the item

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S59, 6 AC31]
- **Hand-off:** spec-to-code
- **Before:** The stamp is written once at the start, and an absent stamp raises the item.
- **After:** So built, the start record standing in where it names the commit. The re-run of a refused bar removes the stamp first, so its clock is its own. With neither here the item is raised at once.
- **Cause:** builder discovery
- **Reason:** The start record of a bar that began before this change names its commit and has no stamp.
- **Evidence:** `tools/loop/deploy_items.py#read_core_start`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
