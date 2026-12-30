# DEPL-dShippedRelease-22 deviation 1264 — a filled-by of the wrong shape is refused too

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-22@rev-9` [2 Scope, S9]
- **Hand-off:** spec-to-code
- **Before:** A filled-by that is not a string is a LoopError.
- **After:** One that is a string and no <kit home>/<file> is a LoopError as well.
- **Cause:** builder discovery
- **Reason:** Such a row resolves to no kit in any tree, so the value would be refused everywhere, with a line that blames the install.
- **Evidence:** `tools/loop/guard.py#check_expansion_value`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
