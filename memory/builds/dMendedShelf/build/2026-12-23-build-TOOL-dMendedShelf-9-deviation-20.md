# TOOL-dMendedShelf-9 deviation 20 — F1's probe values land in the pass commit, observed before the first edit, not in a commit before the fix's

**Serves:** deviation TOOL-dMendedShelf-9

- **Departs from:** `TOOL-dMendedShelf-9@rev-2` [6 AC2]
- **Hand-off:** spec-to-code
- **Before:** the ledger holds the probe's fact count, head count and nothing.md list, recorded before the fix's commit
- **After:** the probe ran at BASE before any edit and the ledger's F1 section records its values, but the ledger is committed in the pass commit beside the fix
- **Cause:** builder discovery
- **Reason:** the pre-commit hook's check 9 renders the build index over the worktree, where the ask door has already staged its rows, so a ledger-only commit ahead of the fix reds unless it carries generated rows for records it does not hold; the observation order is the ledger's own text
- **Evidence:** tools/memory-tree/gov_record.py#write_new_ask
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-9
- **Made-by:** lease-dMendedShelf
- **Origin:** written
