# TOOL-aProppedDoor-5 deviation 19 — the push reads its commits with three git calls and asks once what has landed

**Serves:** deviation TOOL-aProppedDoor-5

- **Departs from:** `TOOL-aProppedDoor-5@rev-1` [§4 Which rules of the definition are asked]
- **Hand-off:** spec-to-code
- **Before:** two git calls for the list, then one call of the definition for each judged commit that writes outside a build folder.
- **After:** one call reads the messages, one the changed paths and one the READMEs and run records of every commit together, and a few more name the landed tip once for the push.
- **Cause:** builder discovery
- **Reason:** the state of a run is read in each commit's own tree, and one batched call answers it for the whole push where a call for each commit would grow with it.
- **Evidence:** `tools/unattended/unattended.sh#check_pushed_work`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-5
- **Made-by:** lease-aProppedDoor
- **Origin:** written
