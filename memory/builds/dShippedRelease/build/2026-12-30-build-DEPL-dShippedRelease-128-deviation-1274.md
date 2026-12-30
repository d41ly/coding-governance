# DEPL-dShippedRelease-128 deviation 1274 — the population is landed by one mint and is not graded at a supposed exit 0

**Serves:** deviation DEPL-dShippedRelease-128

- **Departs from:** `DEPL-dShippedRelease-128@rev-7` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The case prints `accepted` or `refused` per entry for rc 0 under `derive_home_ctx`.
- **After:** One script of each entry is moved in the clone, and one `mint` raises them all and runs every regenerate they declare. An entry reads `accepted` where its raise was printed and that `mint` exited 0. Where it exited otherwise every entry reads `refused`, and the row on the exit quotes where it stopped.
- **Cause:** builder discovery
- **Reason:** An exit 0 read outside `cmd_mint` cannot see the failing case of section 7, which is a change of `cmd_mint`. DEPL-dShippedRelease-145 restates S1 so, and nothing between needs the first shape.
- **Evidence:** tools/govkit/matrix.py#check_mint_population
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-128
- **Made-by:** lease-dShippedRelease
- **Origin:** written
