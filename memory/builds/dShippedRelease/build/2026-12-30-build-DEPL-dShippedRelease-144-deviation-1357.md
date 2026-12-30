# DEPL-dShippedRelease-144 deviation 1357 — no copy of the remote ladder in the release program, and the two cases are names

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-6` [2 S24, S29 and S41, 6 AC16 and AC21, 7]
- **Hand-off:** spec-to-code
- **Before:** `read_first_parent_line` carries the `remote_ladder_py` block, the grep prints count 1, and `pick-other-branch` and `pick-shallow` are cases of their own.
- **After:** `read_release_line` asks the driver and `read_advertised_tip`, which ask the ladder, so no block is copied and the grep prints nothing. It asks whether the clone is shallow ahead of every other read and says `dead probe · shallow clone`, where it was `refused` before. The two names are names of `pick-stop`, whose landings they read: `check_other_branch` leaves a `main` on the remote at the first landing and lands on `trunk`.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED for the block by DEPL-dShippedRelease-124, deviation 1041, DEPL-dShippedRelease-134, deviation 1074, and DEPL-dShippedRelease-138, deviation 1347. A world of its own for each name would pay for the same landings again.
- **Evidence:** `tools/integrations/release.py#read_release_line`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
