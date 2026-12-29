# DEPL-dShippedRelease-26 deviation 1222 — the halves are answered by a function and not by the constant

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-26@rev-8` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** `tools/run-gates/held_halves.py#HOSTS` is read from the rows' `half` fields, and `--half` admits `all` beside them.
- **After:** `read_hosts` answers the halves, `HALF_RULES` holds the rule of each, and `--half` admits `bar` too, the partition of S3's plain bar. The rows are loaded by the module's name when a half is asked for.
- **Cause:** builder discovery
- **Reason:** The runner and four suites import this file for one constant. A constant filled at import would read the registry in each, and an import line would put every module the matrix reads under the guard of two legs.
- **Evidence:** `tools/run-gates/held_halves.py#read_hosts`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
