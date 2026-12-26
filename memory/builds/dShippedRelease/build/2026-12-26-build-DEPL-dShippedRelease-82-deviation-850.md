# DEPL-dShippedRelease-82 deviation 850 — the case is observed in this pass, its stub bar the landing world's own hook

**Serves:** deviation DEPL-dShippedRelease-82

- **Departs from:** `DEPL-dShippedRelease-82@rev-3` [6, AC1]
- **Hand-off:** spec-to-code
- **Before:** The stub bar is unit 4 work, order 10, so the main loop observes the case at the close.
- **After:** The case runs over the landing world that DEPL-dShippedRelease-12 built, whose hook stands in for the bar, and it was observed in this pass.
- **Cause:** builder discovery
- **Reason:** That world landed first, with a bare remote, two clones, this tree lander and a planted bar verdict, so nothing of unit 4 is needed.
- **Evidence:** `tools/loop/deploy_items.py#LandingWorld`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-82
- **Made-by:** lease-dShippedRelease
- **Origin:** written
