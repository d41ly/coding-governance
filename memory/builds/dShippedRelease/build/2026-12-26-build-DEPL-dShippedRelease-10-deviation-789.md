# DEPL-dShippedRelease-10 deviation 789 — a step applies by the kits a target claims, and the landed step program is restored

**Serves:** deviation DEPL-dShippedRelease-10

- **Departs from:** `DEPL-dShippedRelease-10@rev-9` [4, Files touched and AC11]
- **Hand-off:** spec-to-code
- **Before:** AC11 owes an update that carries the claim out and exits 0, and Files touched names no step reader, walk harness or runtime descriptor; deviation 788 met half of it by editing the landed program of U1 and U2.
- **After:** `update` walks a kit's step only where the target claims that kit and each kit the row's new `needs-kits` names, the two unattended dissolve rows of the runtime kit name `unattended`, their program is back at its landed bytes, and the upgrade-walk harness leaves out the steps release-0 does not claim.
- **Cause:** builder discovery
- **Reason:** every step was pending for every target, so each step whose kit was never installed stopped the update in turn; a landed step's program is frozen, so that earlier edit owed a new step, and `needs-kits` is a key the freeze leaves free, as `needs-target` is.
- **Evidence:** `tools/govkit/upgrade_steps.py#derive_unclaimed_steps` and `tools/govkit/upgrade_walk.py#main`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-10
- **Made-by:** lease-dShippedRelease
- **Origin:** written
