# DEPL-dShippedRelease-78 deviation 1295 — the census asks whether the answer of the mode decides, in the function that starts the process

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S57, 6 AC47]
- **Hand-off:** spec-to-code
- **Before:** The census grades each call from `_cmd_update` for a guard that reads the mode.
- **After:** It grades each spawn of a `refuse` function: it stands behind an `if` that asks the mode and leaves, or in the other arm of one. The plant is `census-unguarded`.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-16 put the refusals into the functions, by deviations 1145 and 1148, so a guard at a caller would red the shipped engine. What was left of the finding is that a read whose answer decides nothing passed.
- **Evidence:** `tools/govkit/offer.py#test_guarded`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
