# DEPL-dShippedRelease-15 deviation 920 — a step-less outcome for a holder that was taken over

**Serves:** deviation DEPL-dShippedRelease-15

- **Departs from:** `DEPL-dShippedRelease-15@rev-8` [4, The items]
- **Hand-off:** spec-to-code
- **Before:** The outcomes of item.release.route are rolled-forward, rolled-back and halted, and those of item.release.record are next and exit.
- **After:** Both rows gain dropped, routed to end.
- **Cause:** builder discovery
- **Reason:** S10 and AC5 give a rollback whose compare-and-swap is refused no record and no release of the lease, and a record is written only while the lease stands, so each item has an end its outcome set did not hold, and the definition refuses a word outside the set.
- **Evidence:** `tools/loop/loop.toml#item.release.route`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-15
- **Made-by:** lease-dShippedRelease
- **Origin:** written
