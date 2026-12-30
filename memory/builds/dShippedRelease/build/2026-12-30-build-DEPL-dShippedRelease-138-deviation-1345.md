# DEPL-dShippedRelease-138 deviation 1345 — a release that is down under roll-forward halts nothing, and a stale retry ends its pass

**Serves:** deviation DEPL-dShippedRelease-138

- **Departs from:** `DEPL-dShippedRelease-138@rev-12` [2 S18 and S37, 6 AC8 and AC25]
- **Hand-off:** spec-to-code
- **Before:** A dead read on the exit-5 route ends halted with one release-halted under every deploy.on-verify-fail, and so does a read-current that fails after the retry.
- **After:** Under roll-forward the route reads no verified commit, so nothing there can be dead: it ends rolled-forward, asks no owner and is recorded once the remote is back. A plant holds that. A retry that reads stale ends the pass with no read after it. A read-current that fails ahead of a rollback halts once, as it did.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED by DEPL-dShippedRelease-105, deviation 1040, and by DEPL-dShippedRelease-78, deviation 1301. No road ends in a trace, which is what the two criteria are red for.
- **Evidence:** `tools/integrations/release.py#run_release_route`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-138
- **Made-by:** lease-dShippedRelease
- **Origin:** written
