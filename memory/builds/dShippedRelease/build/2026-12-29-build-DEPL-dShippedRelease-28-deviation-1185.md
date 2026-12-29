# DEPL-dShippedRelease-28 deviation 1185 — the patch of a gov leg needs more than the schema of its kind

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [6 AC2]
- **Hand-off:** spec-to-code
- **Before:** With a schema registered for kind.gate-leg, the ceiling patch lands with the pin of the leg of gov.
- **After:** It lands where the kind has a namespace row too, whose source holds the legs of gov, as the fixture plants. With a schema and no such row the patch prints held, naming the leg. A held leg also names the unit that lands the schema.
- **Cause:** builder discovery
- **Reason:** The composition reads the rows of gov from the namespace of the kind, and none is keyed gate-leg, so there is no row to pin.
- **Evidence:** `tools/playbook/adopt_declarations.py#derive_leg_proposals`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
