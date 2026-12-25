# TOOL-aSingleRefusal-4 deviation 1 — the list of touched files leaves out the records the commit has to carry

**Serves:** deviation TOOL-aSingleRefusal-4

- **Departs from:** TOOL-aSingleRefusal-4@rev-2 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the unit touches the thirteen files of the list, of which `memory/project/shell-role.txt` is the one under `memory/`
- **After:** its first commit also carries the widen record that `ratchet.py widen` writes for that ledger, this record, the index files the generator renders over both, and the re-stamp of the kickoff manifest
- **Cause:** builder discovery
- **Reason:** a widened row names its record, the memory hygiene leg refuses a commit whose rendered index does not name a record it adds, and the manifest's own check refuses a commit that moves the watched `tools/gate-legs.json` with no re-stamp, so the commit cannot be made from the listed files alone
- **Evidence:** the rows of `memory/project/shell-role.txt` that name widen 4, check 9 of tools/memory-tree/check-memory-hygiene.sh, and the `watch` line of memory/guides/SESSION-KICKOFF.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSingleRefusal under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSingleRefusal-4
- **Made-by:** lease-aSingleRefusal
- **Origin:** written
