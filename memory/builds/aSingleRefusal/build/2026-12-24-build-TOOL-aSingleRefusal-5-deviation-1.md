# TOOL-aSingleRefusal-5 deviation 1 — the list of touched files leaves out the records the commit has to carry

**Serves:** deviation TOOL-aSingleRefusal-5

- **Departs from:** TOOL-aSingleRefusal-5@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the unit touches the eight files of the list, of which `memory/project/shell-role.txt` is the one under `memory/`
- **After:** its commit also carries the widen record that `ratchet.py widen` writes for that ledger, the unit's two deviation records, and the index files the generator renders over them
- **Cause:** builder discovery
- **Reason:** a widened row names its record, and the memory hygiene leg refuses a commit whose rendered index does not name a record it adds, so the commit cannot be made from the listed files alone
- **Evidence:** the rows of `memory/project/shell-role.txt` that name widen 5, and check 9 of tools/memory-tree/check-memory-hygiene.sh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSingleRefusal under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSingleRefusal-5
- **Made-by:** lease-aSingleRefusal
- **Origin:** written
