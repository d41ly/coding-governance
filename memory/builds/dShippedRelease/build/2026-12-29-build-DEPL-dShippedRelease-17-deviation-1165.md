# DEPL-dShippedRelease-17 deviation 1165 — the owner item of a failed step goes into the target's own mailbox, and gov's own tree raises none

**Serves:** deviation DEPL-dShippedRelease-17

- **Departs from:** `DEPL-dShippedRelease-17@rev-7` [4 Design The outcomes]
- **Hand-off:** spec-to-code
- **Before:** step-failed routes to one owner item, with no word on whose mailbox.
- **After:** print_walk_outcome runs owner_items.py in the target, under kitsUpdate, and says so where the target takes none. On gov's own tree the walk of a landing raises none, and an offer prints no word and raises none.
- **Cause:** builder discovery
- **Reason:** The choice is the target owner's. On gov's own tree a rollback is refused, and the lander stops on the exit.
- **Evidence:** `tools/govkit/kit_walk.py#print_walk_outcome`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-17
- **Made-by:** lease-dShippedRelease
- **Origin:** written
