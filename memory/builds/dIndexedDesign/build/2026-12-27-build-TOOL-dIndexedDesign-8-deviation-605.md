# TOOL-dIndexedDesign-8 deviation 605 — the pass writes past Files touched, and mints no loop kit version

**Serves:** deviation TOOL-dIndexedDesign-8

- **Departs from:** `TOOL-dIndexedDesign-8@rev-7` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names no tree_lib.py, no loop readme, no help page but the policy reference, no agent file, and has KIT_LOOP_VERSION move
- **After:** the loop readme, help/loop.md and help/policy.md state the widened behaviour, tree_lib.py gains the tokens, the agent files, the maps, the kickoff stamp and the shell-line rows follow, and the version line is left
- **Cause:** builder discovery
- **Reason:** a user-facing change is done with its page, a generated file is rendered where its source moved, and the build brief gives the version to the lander
- **Evidence:** `tools/loop/README.md`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-8
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
