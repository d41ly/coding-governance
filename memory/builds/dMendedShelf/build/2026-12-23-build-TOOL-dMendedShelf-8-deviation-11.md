# TOOL-dMendedShelf-8 deviation 11 — the kit version constants are left to the lander's mint

**Serves:** deviation TOOL-dMendedShelf-8

- **Departs from:** `TOOL-dMendedShelf-8@rev-1` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists the version constants of the two kits, as the kit epoch leg asks
- **After:** no version constant moves on the branch: KIT_MEMORY_TREE_VERSION and the review-harness version line stay as BASE holds them, and the lander mints both at landing
- **Cause:** builder discovery
- **Reason:** kit versions are minted by the lander onto the advertised tip, never on a branch (TOOL-aMendedFleet-65), so a branch bump would be re-minted or conflict with the build's other units
- **Evidence:** `tools/push-main.sh@fab863cb:27`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-8
- **Made-by:** lease-dMendedShelf
- **Origin:** written
