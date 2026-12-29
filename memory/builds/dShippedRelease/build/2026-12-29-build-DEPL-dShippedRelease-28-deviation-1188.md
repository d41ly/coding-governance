# DEPL-dShippedRelease-28 deviation 1188 — the grep of AC7 was met before this unit, and the case it names owes a line in a held file

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [6 AC7]
- **Hand-off:** spec-to-code
- **Before:** grep -c prints at least 2 in govkit.py, and the case hooks-install names adopt declarations on the order of the install.
- **After:** The grep printed 2 before the change. The install now leaves the order, seen by the case, whose list of an install hooks still holds two and so misses.
- **Cause:** builder discovery
- **Reason:** kit_walk.py is held by DEPL-dShippedRelease-67 while this unit is built. The cases hooks-install, install, attend-all, attend-fails and attend-dies each owe the third hook.
- **Evidence:** `tools/govkit/govkit.py#KIT_HOOKS`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
