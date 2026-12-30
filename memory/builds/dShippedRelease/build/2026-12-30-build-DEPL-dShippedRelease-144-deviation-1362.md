# DEPL-dShippedRelease-144 deviation 1362 — one line says that the clone was built and what was copied over it

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-6` [2 S17 and S18, 6 AC10, AC11 and AC18]
- **Hand-off:** spec-to-code
- **Before:** One line reads `mint clone built` and another `overlay`, and each `cost:` line of a spec is corrected.
- **After:** One line holds both, `mint clone built · overlay · <n> path(s)`. A clone that git still finds changed after a case raises, so nothing has to look between cases. The plant is a function of the answers now, and a descriptor in the clone names each of them. AC2 of DEPL-dShippedRelease-127 reads so since: with one answer respelled the next that is refused is named, and `not armed` is printed where none is left.
- **Cause:** builder discovery
- **Reason:** Two lines on one event would drift. The cost of a case is an estimate of its spec, and this unit edits none.
- **Evidence:** `tools/govkit/matrix.py#build_mint_clone`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
