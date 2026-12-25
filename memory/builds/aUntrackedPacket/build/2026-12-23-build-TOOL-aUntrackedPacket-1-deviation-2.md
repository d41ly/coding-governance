# TOOL-aUntrackedPacket-1 deviation 2 — two of the four lists have no shrink over an uncommitted change

**Serves:** deviation TOOL-aUntrackedPacket-1

- **Departs from:** TOOL-aUntrackedPacket-1@rev-1 [4. Design / Migration]
- **Hand-off:** spec-to-code
- **Before:** each list drops its rows through its own shrink
- **After:** memory/project/record-kinds-legacy.txt lost the 418 rows (DERIVED: `git show 36c4a2ea80 -- memory/project/record-kinds-legacy.txt`) keyed by the 22 removed packets by a key match, and memory/project/code-purpose-pending.txt was written from its own measure over the tree this commit holds
- **Cause:** builder discovery
- **Reason:** record_kinds.py has a seed verb and no shrink, and a seed would admit rows of today; code_enrich.py --write reads HEAD, which still holds the removed functions until this commit lands
- **Evidence:** the usage lines of tools/memory-tree/record_kinds.py, and read_live_record in tools/playbook/code_enrich.py
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aUntrackedPacket under build.divergence proceed-recorded
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aUntrackedPacket-1
- **Made-by:** owner
- **Origin:** written
