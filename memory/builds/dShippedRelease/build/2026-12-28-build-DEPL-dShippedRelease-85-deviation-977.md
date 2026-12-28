# DEPL-dShippedRelease-85 deviation 977 — the compare cut out turns AC1 red and not AC2

**Serves:** deviation DEPL-dShippedRelease-85

- **Departs from:** `DEPL-dShippedRelease-85@rev-4` [7 New arm]
- **Hand-off:** spec-to-code
- **Before:** Both criteria share one failing case, the compare cut out.
- **After:** With the compare cut out AC1 goes red, and so does the reading of the term over each table in check_count_reads. AC2 stands, since the verb never asks the compare. Its failing case is a table read by the place of a cell and not by the name of its column, which check_count_reads turns red.
- **Cause:** builder discovery
- **Reason:** AC2 observes that the writer and the term agree, and only a change of the shared read or of one side alone can part them.
- **Evidence:** `tools/loop/deploy_fixture.py#check_count_reads`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-85
- **Made-by:** lease-dShippedRelease
- **Origin:** written
