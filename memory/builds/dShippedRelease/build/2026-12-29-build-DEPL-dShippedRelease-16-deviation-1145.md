# DEPL-dShippedRelease-16 deviation 1145 — the census is derived at HEAD, and the suite reads its population from the same function

**Serves:** deviation DEPL-dShippedRelease-16

- **Departs from:** `DEPL-dShippedRelease-16@rev-4` [4 Design The census]
- **Hand-off:** spec-to-code
- **Before:** The table names exempt_leg as the unreachable site and holds no row for run_bounded, run_tree_kill or check_hole_open.
- **After:** check_hole_open takes exempt_leg's place, run_bounded and run_tree_kill are gov rows, and derive_offer_census in offer.py is what both the plants and the suite's arm call. The D1 arm takes its spawns from the same reader, its map loses three stale rows, and two M2 arms that were red over write_kit_restore follow a helper to its own callers.
- **Cause:** builder discovery
- **Reason:** Units that landed since moved the spawns, and two readings of one population would drift.
- **Evidence:** `tools/govkit/offer.py#derive_offer_census`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-16
- **Made-by:** lease-dShippedRelease
- **Origin:** written
