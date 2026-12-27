# TOOL-aProppedDoor-2 deviation 11 — the outputs of the index generator are judged after the render that makes them anew

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-1` [§4 The steps, §6 AC6]
- **Hand-off:** spec-to-code
- **Before:** step 4 asks check 114 of everything the tree changes, before the render.
- **After:** a path that GENERATED_INDEXES pairs with the index generator is left out of that question, and where one was, the whole stage is judged after the render and before the commit.
- **Cause:** builder discovery
- **Reason:** after a refused preflight HEAD holds the views the first call rendered, and the repair that preflight asked for makes them stale, so the second call of AC6 was refused at check 114 over memory/LIVE.md, which its own render would have made right.
- **Evidence:** `tools/unattended/unattended.sh#check_branch_carried`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-2
- **Made-by:** lease-aProppedDoor
- **Origin:** written
