# DEPL-dShippedRelease-138 deviation 1347 — the release reads its remote through the driver, and no ladder is copied into it

**Serves:** deviation DEPL-dShippedRelease-138

- **Departs from:** `DEPL-dShippedRelease-138@rev-12` [2 S24 and 6 AC13]
- **Hand-off:** spec-to-code
- **Before:** read_release_refs carries the remote_ladder_py block, with a parity row, and with no remote prints no remote.
- **After:** No such function was minted and no block is copied. The records come through the driver and the tip through read_advertised_tip, each of which finds the one remote under any name. A clone with none is refused, exit 2, on the line that says it does not declare exactly one remote, and promotes nothing. A plant holds that, and help/release.md says what to do.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED by DEPL-dShippedRelease-124, deviation 1041, and by DEPL-dShippedRelease-134, deviation 1074. A copy of the block with no caller is dead code.
- **Evidence:** `tools/integrations/release.py#read_release_line`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-138
- **Made-by:** lease-dShippedRelease
- **Origin:** written
