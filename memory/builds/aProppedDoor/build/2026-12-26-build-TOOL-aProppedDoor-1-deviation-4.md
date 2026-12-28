# TOOL-aProppedDoor-1 deviation 4 — with two measured tips the base is where HEAD parted from both

**Serves:** deviation TOOL-aProppedDoor-1

- **Departs from:** `TOOL-aProppedDoor-1@rev-1` [§4 Which base]
- **Hand-off:** spec-to-code
- **Before:** the base is the merge base of HEAD and the measured tip, and under primary the table names two tips.
- **After:** the base is what `git merge-base HEAD <advertised tip> <local default branch>` prints, the newest commit HEAD shares with either, and the recipe names the advertised tip.
- **Cause:** builder discovery
- **Reason:** the merge base with the advertised tip alone would show the unlanded commits of the local default branch in the README registry and refuse a row that this build added, where primary may gain no such refusal.
- **Evidence:** `tools/unattended/unattended.sh#check_branch_carried`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-1
- **Made-by:** lease-aProppedDoor
- **Origin:** written
