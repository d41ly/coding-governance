# TOOL-aProppedDoor-5 deviation 40 — a commit being made is measured from the local default branch too, and the registry may differ from there by the one row

**Serves:** deviation TOOL-aProppedDoor-5

- **Departs from:** `TOOL-aProppedDoor-5@rev-3` [§4 What is refused]
- **Hand-off:** spec-to-code
- **Before:** a path whose entry equals its entry at the merge base of the parent and the landed tip is left out first, and every other path is compared with the parent alone.
- **After:** under a LANDER_MODE that is not in-place a commit being made is measured from two points, the merge base with the landed tip and the one with that tip and the local default branch together, and a path is left out only where it equals both. A push is measured from the first alone. The registry is left out as well where the one row of the judged build is all that sets it apart from each of those points.
- **Cause:** builder discovery
- **Reason:** items 3 and 4 of round 3: undoing work landed on the local branch alone passed with no run, and taking a stray registry row back was refused. The review asked the commit to use the second point alone, which would admit at the commit what the push then refuses, where it cannot be put right in place, so both are asked.
- **Evidence:** tools/unattended/unattended.sh#check_work_recorded
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
