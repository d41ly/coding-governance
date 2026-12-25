# TOOL-dBridgedDrive-1 deviation 1 — the file list of AC5 is read outside memory

**Serves:** deviation TOOL-dBridgedDrive-1

- **Departs from:** `TOOL-dBridgedDrive-1@rev-2` [6. Acceptance criteria, AC5]
- **Hand-off:** spec-to-code
- **Before:** `git grep -l "^# >>> derive_rel_path"` over the whole tree lists the canonical and the seven carriers
- **After:** the same command with the pathspec `:!memory` lists those eight files; with no pathspec it lists the spec too
- **Cause:** builder discovery
- **Reason:** section 4 of the spec shows the block in a code fence, its opening marker at column 0, so the unscoped command matches the spec itself
- **Evidence:** `git grep -l "^# >>> derive_rel_path"` over this pass's tree prints nine files
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBridgedDrive under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dBridgedDrive-1
- **Made-by:** owner
- **Origin:** written
