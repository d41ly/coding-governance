# DEPL-dShippedRelease-1 deviation 837 — deploy_items.py stands already, holding the scratch world

**Serves:** deviation DEPL-dShippedRelease-1

- **Departs from:** `DEPL-dShippedRelease-1@rev-8` [4, Evidence]
- **Hand-off:** spec-to-code
- **Before:** Neither `deploy_items.py` nor the fixture's scratch world exists, so the fixture builds its own remote and clones.
- **After:** The record joins the module DEPL-dShippedRelease-11 and DEPL-dShippedRelease-12 made, and the fixture reuses its `LandingWorld`, the plant runner factored out of `run_landing_fixture`.
- **Cause:** builder discovery
- **Reason:** A second world would be a copy of the one that already drives this tree's lander in two clones.
- **Evidence:** `tools/loop/deploy_items.py#LandingWorld`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-1
- **Made-by:** lease-dShippedRelease
- **Origin:** written
