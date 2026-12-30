# DEPL-dShippedRelease-178 deviation 1486 — the red of a whole offer is seen on its report alone

**Serves:** deviation DEPL-dShippedRelease-178

- **Departs from:** `DEPL-dShippedRelease-178@rev-1` [4 The cases]
- **Hand-off:** spec-to-code
- **Before:** Each of the first three halves also runs with the line that sets the pin taken out of the program, and there the canary has to appear.
- **After:** For `reader-beside` and `reader-path` that second run is `read_offer_composition` over the same tree and not a second whole offer. The offer itself is made once, with the pin in place.
- **Cause:** builder discovery
- **Reason:** The program and the tree are the ones of the offer, whose order already shows that it asked for the reader by name. A second offer to a second adopter would add its own time to the leg and no other observation.
- **Evidence:** `tools/govkit/offer.py#check_reader_case`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-178
- **Made-by:** lease-dShippedRelease
- **Origin:** written
