# DEPL-dShippedRelease-78 deviation 1300 — the offered report runs in a process of gov's own, with gov's change records beside the adopter's

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S60, 6 AC50]
- **Hand-off:** spec-to-code
- **Before:** The offer computes the composition report in gov's process.
- **After:** A child process of gov's renderer does, under the update's isolation, at the adopter's own tool root, and reads gov's change records as well. A report that does not read is one line of the order and stops no offer.
- **Cause:** builder discovery
- **Reason:** The renderer starts git and the policy reader over a tree nobody trusts, so it runs where the update runs. No kit ships gov's change records, so without them an ended row refuses the whole report, as deviation 1194 found.
- **Evidence:** `tools/govkit/offer.py#read_offer_composition`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
