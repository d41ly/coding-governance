# DEPL-dShippedRelease-52 deviation 947 — outcome keeps the class of a landing whose prior tip does not derive, and the pin is what exits 2

**Serves:** deviation DEPL-dShippedRelease-52

- **Departs from:** `DEPL-dShippedRelease-52@rev-5` [2, S2 and 5, error states]
- **Hand-off:** spec-to-code
- **Before:** With no merge on the line the derivation exits 2, and the no-record branch of the outcome reader calls it, so the verb would exit 2 with no class.
- **After:** The derivation raises, naming the SHA. The reader keeps landed-ungated, prints the tip as - and prior-source as prior-underived with the reason, exit 0, and review_pin.py exits 2 on it naming the SHA.
- **Cause:** builder discovery
- **Reason:** The landing record written on a taking-over node needs the class and no tip. DEPL-dShippedRelease-1 AC3 holds that over a history with no merge, and an exit 2 there would refuse the record.
- **Evidence:** `tools/loop/deploy_fixture.py#check_landing_takeover`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-52
- **Made-by:** lease-dShippedRelease
- **Origin:** written
