# DEPL-dShippedRelease-20 deviation 1158 — no order file of a hook is written here, so no name for one is minted

**Serves:** deviation DEPL-dShippedRelease-20

- **Departs from:** `DEPL-dShippedRelease-20@rev-4` [4 Design Inventory]
- **Hand-off:** spec-to-code
- **Before:** The order file prefix update-attended-hook- is minted by this unit.
- **After:** The offer's order holds each hook as a section, and no file of its own is written. write_row_order gives the kind attended-hook that name when DEPL-dShippedRelease-17 files one.
- **Cause:** builder discovery
- **Reason:** A constant that nothing here reads would be scaffolding.
- **Evidence:** `tools/govkit/govkit.py#write_row_order`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-20
- **Made-by:** lease-dShippedRelease
- **Origin:** written
