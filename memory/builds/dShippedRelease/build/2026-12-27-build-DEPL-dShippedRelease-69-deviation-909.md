# DEPL-dShippedRelease-69 deviation 909 — a hold a draw mints says so in its record

**Serves:** deviation DEPL-dShippedRelease-69

- **Departs from:** `DEPL-dShippedRelease-69@rev-6` [2, S7 and S8, and 4, Inventory]
- **Hand-off:** spec-to-code
- **Before:** `--for draw` over an absent ref creates a `held` record, parentless at epoch 1, and S7 takes a draw's `held` hold.
- **After:** The minted record carries one more line, `hold: draw`, which the claim table reads as a draw's hold. The refusals are `live-root` and `no-hold`, an unanswering remote refuses a draw `offline` under every `leases.offline`, and a closed build holding only a legacy claim is drawn on as one with no lease.
- **Cause:** builder discovery
- **Reason:** A draw's hold was known by the tombstone beneath it, and a minted one has none. A run's own hold can be parentless too, so without a mark either a draw could write over a paused run or a paused run would read as a tombstone and refuse its own resume.
- **Evidence:** `tools/unattended/unattended.sh#check_draw_root`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-69
- **Made-by:** owner
- **Origin:** written
