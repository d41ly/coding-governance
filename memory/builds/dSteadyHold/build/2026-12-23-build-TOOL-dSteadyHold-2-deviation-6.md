# TOOL-dSteadyHold-2 deviation 6 — the pending-target render arm refuses the lease ref, not every refs/gov ref

**Serves:** deviation TOOL-dSteadyHold-2

- **Departs from:** `TOOL-dSteadyHold-2@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4: the AC3 pending-target arm goes green by calling plan with create_missing true, its refs/gov needle unchanged
- **After:** the arm calls plan with create_missing true and refuses refs/gov/leases/ in the render, since the routes region now names the build's own card ref refs/gov/builds/xAlpha/card
- **Cause:** builder discovery
- **Reason:** a direct plan probe of the pending fixture with create_missing true rendered xRemote (not in this tree) and still read False, because the build-routes region's card ref row contains refs/gov; the arm's claim is that the pending target's ref is never named, which the lease prefix states
- **Evidence:** tools/memory-tree/gen_build_index.py#test_relations
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-2
- **Made-by:** lease-dSteadyHold
- **Origin:** written
