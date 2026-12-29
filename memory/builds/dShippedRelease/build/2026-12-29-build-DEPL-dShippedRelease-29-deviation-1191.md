# DEPL-dShippedRelease-29 deviation 1191 — an offered update can end at 3, and its order names what is gone

**Serves:** deviation DEPL-dShippedRelease-29

- **Departs from:** `DEPL-dShippedRelease-29@rev-4` [4 Migration]
- **Hand-off:** spec-to-code
- **Before:** The offer reads exit 0 or not and its mode prints no report, so it never sees 3.
- **After:** A leg put back is found by the engine itself, which runs in the offer mode too. offer.py takes a 3 with no finding as an update and one with a finding as an order, and both give each lost change a heading of its own and say it on the line of the run.
- **Cause:** builder discovery
- **Reason:** Before this, a 3 read as undeliverable, so an adopter who had deleted a leg would have got no offer at all.
- **Evidence:** `tools/govkit/offer.py#derive_offer_disposition`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-29
- **Made-by:** lease-dShippedRelease
- **Origin:** written
