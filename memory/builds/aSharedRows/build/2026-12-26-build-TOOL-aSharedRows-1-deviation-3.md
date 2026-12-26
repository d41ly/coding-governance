# TOOL-aSharedRows-1 deviation 3 — both plants hold a step more than the spec's, and steps 5 and 7 of dead-on-build move the conf too

**Serves:** deviation TOOL-aSharedRows-1

- **Departs from:** `TOOL-aSharedRows-1@rev-1` [4. Design, The plants]
- **Hand-off:** spec-to-code
- **Before:** `shared-rows` has four steps, the dumps the fourth, `dead-on-build` has eight, and no step of either moves `.memory-tree.conf`
- **After:** `shared-rows` serves one tag, kind and line at two texts as step 4, before the dumps; `dead-on-build` step 5 clears the rows of a conf no live worktree derives, step 7 takes its context under a conf that is then restored, and step 9 gives the third worktree three mis-shaped registries
- **Cause:** review finding
- **Reason:** items 1 to 3 of the closing review's round 1 ask for these observations. Its fix for step 7 changes the conf after the context is read and not before; the third and fourth worktrees still derive the committed conf's key, so that order stays green with the own-key term removed
- **Evidence:** `tools/playbook/gov_tag.py#run_plant`, its `shared-rows` and `dead-on-build` blocks; in a scratch copy each of the five breaks the fix record lists exits 1, and step 7 in the review's order printed `held` with `| {ctx["conf"]}` removed
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aSharedRows-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSharedRows-1
- **Made-by:** owner
- **Origin:** written
