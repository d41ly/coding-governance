# TOOL-aSingleRefusal-7 deviation 3 — the list of touched files leaves out the index files the commit has to carry

**Serves:** deviation TOOL-aSingleRefusal-7

- **Departs from:** TOOL-aSingleRefusal-7@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the unit touches the four files of the list, and its commit carries the widen record
- **After:** the commit also carries this deviation record and the index files the generator renders over the two records
- **Cause:** builder discovery
- **Reason:** the memory hygiene leg refuses a commit whose rendered index does not name a record it adds, so the commit cannot be made from the listed files alone
- **Evidence:** check 9 of tools/memory-tree/check-memory-hygiene.sh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSingleRefusal under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSingleRefusal-7
- **Made-by:** owner
- **Origin:** written
