# DEPL-dShippedRelease-129 deviation 1025 — the close asks the lease's history and not the act, so the failing case cuts the compare of that history

**Serves:** deviation DEPL-dShippedRelease-129

- **Departs from:** `DEPL-dShippedRelease-129@rev-3` [7]
- **Hand-off:** spec-to-code
- **Before:** S1 and S4 say the exit 1 of the released act is the second compare of the term, and section 7 stages that act stubbed to exit 0.
- **After:** The plant of S1 is refused by the last compare of check_handed_over, which asks read_handover_epoch in the loop kit. The failing case that turns AC1 red is that compare cut out. The plant of S3 is refused by the compare ahead of it, and cutting that one turns AC3 red.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-123 landed one reader of a lease history under the term and the act, so the close never spawns the act and a stub of it moves nothing. The compares also run in another order, and each plant still fails exactly one of them.
- **Evidence:** `tools/loop/deploy_items.py#check_handed_over`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-129
- **Made-by:** lease-dShippedRelease
- **Origin:** written
