# DEPL-dShippedRelease-20 deviation 1161 — the hook cases run on the offer's leg, and the suite reads the table over the real kits

**Serves:** deviation DEPL-dShippedRelease-20

- **Departs from:** `DEPL-dShippedRelease-20@rev-4` [7 Gates]
- **Hand-off:** spec-to-code
- **Before:** An arm of tools/govkit/selftest.py runs the canaries and the shape compare through offer.py --fixture.
- **After:** Every plant is a case of offer.py's own leg. check_kit_hooks of the suite calls the functions: each command is a file its kit ships there, one kit's prefix moves its command alone, and an unclaimed kit is one note.
- **Cause:** builder discovery
- **Reason:** Both legs run on a bar, and a second run of the same cases over a world of its own buys nothing.
- **Evidence:** `tools/govkit/selftest.py#check_kit_hooks`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-20
- **Made-by:** lease-dShippedRelease
- **Origin:** written
