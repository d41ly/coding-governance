# DEPL-dShippedRelease-113 deviation 1004 — the return is refused by the first key that fails, the keys the record is written from among them

**Serves:** deviation DEPL-dShippedRelease-113

- **Departs from:** `DEPL-dShippedRelease-113@rev-5` [2 S1 S4]
- **Hand-off:** spec-to-code
- **Before:** S1 admits on report, exit and pending, and S4 lists four refusals.
- **After:** The verb also refuses a return with no round, note or appendix of the kind it writes from, and a landing whose range the pin refuses. A key is named on the line record-clean, not a clean return. A landing with no record of its own exits 1, as dispose-landing does.
- **Cause:** builder discovery
- **Reason:** S2 writes those three keys and the pin's base, so a return whose shape has moved would end in a traceback or in a record with a hole. The line is the one DEPL-dShippedRelease-135 states for its own keys.
- **Evidence:** `tools/loop/deploy_items.py#derive_unclean_key`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-113
- **Made-by:** lease-dShippedRelease
- **Origin:** written
