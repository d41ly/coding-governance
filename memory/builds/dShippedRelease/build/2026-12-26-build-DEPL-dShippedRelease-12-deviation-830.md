# DEPL-dShippedRelease-12 deviation 830 — a re-run that pushed nothing keeps the first landing's prior tip

**Serves:** deviation DEPL-dShippedRelease-12

- **Departs from:** `DEPL-dShippedRelease-12@rev-6` [2, S7]
- **Hand-off:** spec-to-code
- **Before:** `landing_prior_tip` is the tip `cmd_land` or the attended path read before its push, on every class.
- **After:** On the class `nothing-pushed` it is the prior tip the commit's earlier record names, where there is one; `remote-before` still holds the tip this run read.
- **Cause:** builder discovery
- **Reason:** A second attempt replaces the record, and the tip it reads is the landed commit itself, so a run killed between its landing and its landing record would leave an empty range for the release's carried units.
- **Evidence:** `tools/push-main.sh#write_landing_outcome`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-12
- **Made-by:** lease-dShippedRelease
- **Origin:** written
