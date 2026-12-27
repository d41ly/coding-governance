# TOOL-aProppedDoor-5 deviation 17 — the commit that ends a run may carry that run's own record

**Serves:** deviation TOOL-aProppedDoor-5

- **Departs from:** `TOOL-aProppedDoor-5@rev-1` [§4 Which builds a commit is judged for]
- **Hand-off:** spec-to-code
- **Before:** a run whose RUN.md in the commit's tree reads LANDED or ABORTED is finished, so a new file under build/ in that commit is refused.
- **After:** where the commit's tree reads finished and its parent's record is live, the run counts as live for that one commit.
- **Cause:** builder discovery
- **Reason:** the abort verb renders the run record, a new file under build/, and leaves it staged beside the RUN.md that it ends, so the rule would refuse the honest commit that ends an aborted run; the next commit is refused as specced.
- **Evidence:** `tools/unattended/unattended.sh#read_tree_run`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-5
- **Made-by:** lease-aProppedDoor
- **Origin:** written
