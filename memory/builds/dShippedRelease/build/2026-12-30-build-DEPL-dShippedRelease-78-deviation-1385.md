# DEPL-dShippedRelease-78 deviation 1385 — an update that left the adopter's receipt where it was is offered as an order

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-16@rev-5` [2 S6]
- **Hand-off:** spec-to-code
- **Before:** `derive_offer_disposition(report)` answers `update` for an exit 0 with no finding and no step waiting.
- **After:** It takes the release's commit too, and answers `order` where the receipt after the update names another. The order says how many rows nobody can attribute and gives the `adopt` command that clears them.
- **Cause:** builder discovery
- **Reason:** The adopter that landed such a branch read as behind and was offered every later release the same way, and only gov's own output said why.
- **Evidence:** `tools/govkit/offer.py#derive_offer_disposition`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
