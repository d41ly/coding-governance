# DEPL-dShippedRelease-75 deviation 1176 — an offer's own order spells the command from the row's argv, and the offer case runs the real mode

**Serves:** deviation DEPL-dShippedRelease-75

- **Departs from:** `DEPL-dShippedRelease-75@rev-4` [2 Scope S4]
- **Hand-off:** spec-to-code
- **Before:** An offer writes the same row and file, and nothing is said of the offer's order or of offer.py.
- **After:** write_offer_order reads argv where it read command. The case trust-offer runs update --write --offer in the isolation an offer has, where a switch stood in for it.
- **Cause:** builder discovery
- **Reason:** command left the row, so the offer's list would have lost what to run. The offer mode did not exist when the case was written.
- **Evidence:** `tools/govkit/offer.py#write_offer_order`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-75
- **Made-by:** lease-dShippedRelease
- **Origin:** written
