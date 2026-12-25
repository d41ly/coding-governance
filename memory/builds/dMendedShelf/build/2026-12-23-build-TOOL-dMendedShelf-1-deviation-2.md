# TOOL-dMendedShelf-1 deviation 2 — the kit version is left to the lander's mint

**Serves:** deviation TOOL-dMendedShelf-1

- **Departs from:** `TOOL-dMendedShelf-1@rev-2` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists KIT_AGENT_CAP_VERSION in tools/hooks/scratch-guard.js as moving, as the kit epoch leg asks
- **After:** KIT_AGENT_CAP_VERSION stays 1.63 on the branch and no marker carrier moves, since the epoch leg asks a branch for no bump and the lander mints it
- **Cause:** builder discovery
- **Reason:** cmd_epoch's docstring says the lander mints the bump into the landing's mint commit so a branch owes none, and the obligation binds at the push boundary; a bump here would also move marker carriers outside the declared write set
- **Evidence:** `tools/govkit/govkit.py#cmd_epoch`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-1
- **Made-by:** lease-dMendedShelf
- **Origin:** written
