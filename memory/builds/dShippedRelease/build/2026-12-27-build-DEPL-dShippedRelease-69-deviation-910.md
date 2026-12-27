# DEPL-dShippedRelease-69 deviation 910 — no intake receipt ratifies as cadence, so AC8 plants that answer

**Serves:** deviation DEPL-dShippedRelease-69

- **Departs from:** `DEPL-dShippedRelease-69@rev-6` [6, AC8]
- **Hand-off:** spec-to-code
- **Before:** A patch on a live build is refused `not terminal` where the request's intake ratifies `cadence`.
- **After:** The plant stands a runtime kit in that answers `ratifies · cadence`, another request, more words, nothing, and a failure, and takes it out. The patch of a request with no intake record is refused by this tree's own kit.
- **Cause:** builder discovery
- **Reason:** `intake.py` never ratifies a cadence receipt, and a request holding only one is refused by the intake check before the patch rule is read.
- **Evidence:** `tools/loop/placement.py#test_landing_intake`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-69
- **Made-by:** owner
- **Origin:** written
