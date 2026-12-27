# DEPL-dShippedRelease-59 deviation 898 — a records landing is judged over its range, and the commit of the build's move is one of it

**Serves:** deviation DEPL-dShippedRelease-59

- **Departs from:** `DEPL-dShippedRelease-59@rev-5` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** `test_records_landing` is true when the range past the advertised tip is one commit, carrying the `Pass: none` trailer.
- **After:** It is true when the range holds at least one non-merge commit and each stays under the build folder and carries `Pass: none`, or carries no `Pass:` trailer and opens on the subject `loop_transition.py` gives the commit of that build and its move. The subject of a card snapshot stays with DEPL-dShippedRelease-92.
- **Cause:** builder discovery
- **Reason:** `run_landing_records` commits the mailbox copies and then, where the close is due, the move of row T3, which `loop_transition.py` commits with no `Pass:` trailer, and a held landing leaves its commits for the next run, so one landing holds more than one commit.
- **Evidence:** `tools/loop/deploy_items.py#test_records_landing`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-59
- **Made-by:** lease-dShippedRelease
- **Origin:** written
