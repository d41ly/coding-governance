# DEPL-dShippedRelease-16 deviation 1150 — an update that was refused or did not end is undeliverable, and an order gives one command

**Serves:** deviation DEPL-dShippedRelease-16

- **Departs from:** `DEPL-dShippedRelease-16@rev-4` [4 Design The disposition]
- **Hand-off:** spec-to-code
- **Before:** The table has rows for exits 0 and 1 alone, and the order names each kind left unrun and what runs it.
- **After:** An exit past 1 and a run with no report are undeliverable. The report also holds the run's findings. The order of an unfinished update gives the one command that makes it and names the kinds that command starts, and the branch carries the update's own order files, this machine's paths taken out.
- **Cause:** builder discovery
- **Reason:** Every end of the update needs one disposition, and no kit of the release is on an order's branch to run a command of.
- **Evidence:** `tools/govkit/offer.py#derive_offer_disposition`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-16
- **Made-by:** lease-dShippedRelease
- **Origin:** written
