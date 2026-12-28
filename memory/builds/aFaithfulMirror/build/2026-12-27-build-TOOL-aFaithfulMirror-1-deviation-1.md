# TOOL-aFaithfulMirror-1 deviation 1 — AC8 is timed with one dead worktree entry left out of the listing

**Serves:** deviation TOOL-aFaithfulMirror-1

- **Departs from:** `TOOL-aFaithfulMirror-1@rev-1` [6. Acceptance criteria, AC8]
- **Hand-off:** spec-to-code
- **Before:** `read_live_versions(<this worktree>, "tools/playbook")` is timed as it stands, under the base's two kits and under this unit's
- **After:** the timing harness drops from `read_worktree_heads` each entry whose directory is gone, one entry, for the base and for this unit alike; the product code is unchanged
- **Cause:** builder discovery
- **Reason:** the node lists `C:/Temp/vflow-r-bsc_jmdv/r`, an entry locked as `initializing` whose directory no longer exists. Its HEAD holds the registry, so the call refuses it by name under both kits, as designed, and gives no time. The entry is another session's, so it was neither unlocked nor pruned. Until it is, no build on the node collects anything
- **Evidence:** the refusal `worktree c:/Temp/vflow-r-bsc_jmdv/r cannot be read, so nothing is collected`, printed by all four runs of the call as it stands; `tools/playbook/tag_index.py#read_live_versions`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aFaithfulMirror-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aFaithfulMirror-1
- **Made-by:** owner
- **Origin:** written
