# DEPL-dShippedRelease-56 deviation 889 — the brief's DEPL-dShippedRelease-153 rides this unit: the deploy fixture starts fewer processes and overlaps more cases

**Serves:** deviation DEPL-dShippedRelease-56

- **Departs from:** `DEPL-dShippedRelease-56@rev-4` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The estimate gives `tools/loop/deploy_fixture.py` the cases of section 6 alone, and names no leg row.
- **After:** A landing record that is no case's subject is planted by `write_landing_plant`, two cases and the closing walk of `engine-records` are folded into cases that build the same world, some repeated item answers are read in the case's own process, `unittest.mock` loads only in the fixture functions of `deploy_items.py`, `CASE_JOBS` and `CASE_BOUND_S` are set again, and the `deploy items` ceiling and `tools/gate-legs.json` follow the new reading. No world is copied from a template.
- **Cause:** builder discovery
- **Reason:** Measured first: the calls of the driver, the lander and the kits take nearly all of a case and its world hardly any, so a template would have shared the small part and added a world that one case could spoil for the next.
- **Evidence:** `tools/loop/deploy_fixture.py#write_landing_plant` and `tools/loop/deploy_fixture.py#CASE_NAMES`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-56
- **Made-by:** lease-dShippedRelease
- **Origin:** written
