# TOOL-aProppedDoor-5 deviation 36 — a path that reads again as it does where the branch left the landed tip is not judged

**Serves:** deviation TOOL-aProppedDoor-5

- **Departs from:** `TOOL-aProppedDoor-5@rev-2` [§4]
- **Hand-off:** spec-to-code
- **Before:** each path outside every build folder that the commit changes goes to check_opening_writes, compared with the parent; the rule uses parents and the landed tip, and no merge base.
- **After:** where a landed tip is known, a path whose entry equals its entry at the merge base of the compared commit and that tip is left out first. It is the base check 114 measures an opening from, one commit where git finds several.
- **Cause:** builder discovery
- **Reason:** item 4 of round 2: check 114 asks for a stray file to be taken back, and the hook then refused the commit that did it, at check 123.
- **Evidence:** tools/unattended/unattended.sh#check_work_recorded
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
