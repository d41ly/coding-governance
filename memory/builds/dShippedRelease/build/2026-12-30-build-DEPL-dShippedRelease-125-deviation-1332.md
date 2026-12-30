# DEPL-dShippedRelease-125 deviation 1332 — a promotion whose answer was lost

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-125@rev-11` [2 S39, 6 AC28]
- **Hand-off:** spec-to-code
- **Before:** A retry that exits 3 reads what stands there, and an id equal to the target goes to the route in that pass.
- **After:** The pass ends as stale, records nothing, and the next one promotes over what stands, whose red goes to the route. SUPERSEDED by DEPL-dShippedRelease-78, deviation 1301, and by DEPL-dShippedRelease-77 AC4, which holds that a target configured and down is stale under another id. The plant is `promote-drop-after-write`, a name of `promote-restart-fails`.
- **Cause:** builder discovery
- **Reason:** The release program holds a commit and no digest, so it cannot tell that id from another person's.
- **Evidence:** `tools/integrations/release_fixture.py#check_answer_lost`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
