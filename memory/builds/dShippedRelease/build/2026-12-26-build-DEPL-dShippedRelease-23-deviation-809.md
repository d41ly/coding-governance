# DEPL-dShippedRelease-23 deviation 809 — the deployer's mandatory text is shorter, so its roster line fits the one-line rule

**Serves:** deviation DEPL-dShippedRelease-23

- **Departs from:** `DEPL-dShippedRelease-23@rev-4` [4, The role file]
- **Hand-off:** spec-to-code
- **Before:** `mandatory` reads no — when `item.kits.cut` hands it notes, or `release.verify` a verify needing judgment
- **After:** `mandatory` reads no — when `item.kits.cut` or `release.verify` asks
- **Cause:** builder discovery
- **Reason:** with no layer register the roster prints the role, as AC5 asks, and the longer text put its line past `ROSTER_LINE_MAX`, so the verb refused and named nobody
- **Evidence:** `tools/roles/handoff.py#ROSTER_LINE_MAX` and `tools/roles/handoff.py#print_roster`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-23
- **Made-by:** lease-dShippedRelease
- **Origin:** written
