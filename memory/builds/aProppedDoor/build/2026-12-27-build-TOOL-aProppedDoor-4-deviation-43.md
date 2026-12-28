# TOOL-aProppedDoor-4 deviation 43 — the table of the four deferred specs opens each row with a revision

**Serves:** deviation TOOL-aProppedDoor-4

- **Departs from:** `TOOL-aProppedDoor-4@rev-3` [§4 The four deferred specs that edit the same text]
- **Hand-off:** spec-revised
- **Before:** each row opens with another build's id.
- **After:** each row opens with the revision read, and the id follows it.
- **Cause:** builder discovery
- **Reason:** a table row that opens with an id defines it, so memory hygiene check 13 found four ids claimed by two build folders.
- **Evidence:** memory hygiene check 13 in the bar at 1d8c95f6, four lines naming aProppedDoor.
- **Risk:** editorial
- **Approver:** author, the run's main loop, under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
