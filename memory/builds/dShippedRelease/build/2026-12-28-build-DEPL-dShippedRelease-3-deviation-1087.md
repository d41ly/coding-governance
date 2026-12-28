# DEPL-dShippedRelease-3 deviation 1087 — item.kits.notes-review carries a third outcome, probe

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [2 Scope S10]
- **Hand-off:** spec-to-code
- **Before:** The item's outcomes are accurate and inaccurate, both routed to end.
- **After:** Its outcomes are accurate, inaccurate and probe. The first two route to end, and probe to the loop kit's probe program.
- **Cause:** builder discovery
- **Reason:** check_program refuses a role item that carries no probe outcome, so AC12 could not pass.
- **Evidence:** `tools/loop/loop.toml#item.kits.notes-review`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
