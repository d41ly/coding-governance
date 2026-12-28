# DEPL-dShippedRelease-124 deviation 1042 — read_release answers dead probe as a state and does not raise it

**Serves:** deviation DEPL-dShippedRelease-124

- **Departs from:** `DEPL-dShippedRelease-124@rev-5` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** read_release keeps its name, and a dead fetch raises ReleaseReadDead.
- **After:** read_release returns the pair of a state and its fields, dead probe among the states, and release.py read exits 2 on it, 1 on absent and 0 on a record, as DEPL-dShippedRelease-15 built it. read_line_release, its caller in the walk, raises ReleaseReadDead on that state. A read past its bound answered refused, exit 1, and answers dead probe now.
- **Cause:** builder discovery
- **Reason:** The state is the shape of read_landing, and the verb prints it. Every reader that acts on a release goes through read_line_release.
- **Evidence:** `tools/integrations/release.py#read_record`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-124
- **Made-by:** lease-dShippedRelease
- **Origin:** written
