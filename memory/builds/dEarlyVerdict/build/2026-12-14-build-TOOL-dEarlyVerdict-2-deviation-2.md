# TOOL-dEarlyVerdict-2 deviation 2 — the staged verb reads the unit and a record's address without the slug grammar, whose policy reads break the cost rule

**Serves:** deviation TOOL-dEarlyVerdict-2

- **Departs from:** `TOOL-dEarlyVerdict-2@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** step 7 reads the unit by tree_lib.parse_spec_h1 and each record by read_record, and Cost names a python start, the import, the strip, the key rule, the front-matter import and one ls-files with its batch
- **After:** the unit is the first unfenced H1 whose first token is <FAMILY>-<letters and digits>-<n>, and a record's address is derive_record_address over its first **Departs from:** field read with build_records.FIELD; read_record keys its address through the same derive_record_address
- **Cause:** builder discovery
- **Reason:** parse_spec_h1 and read_record each bind the slug grammar, whose first use runs three policy.py get processes; with them AC1's command read 1655 2058 2442 2550 2212 ms on node d, median 2212, past AC8's 1000 ms, and profiled parse_spec_h1 at 1046 ms of a 1358 ms verb; without them it read 601 513 502 524 530 ms. The looser slug match can refuse a spec whose H1 slug the grammar refuses, where the push reads no unit, so the class is stricter
- **Evidence:** tools/memory-tree/id_grammar.py#read_slug_policy
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-2
- **Made-by:** lease-dEarlyVerdict
