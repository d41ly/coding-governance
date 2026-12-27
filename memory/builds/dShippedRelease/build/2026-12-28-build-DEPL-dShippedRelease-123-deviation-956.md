# DEPL-dShippedRelease-123 deviation 956 — the hand-over stands on the record that names the landing, not on any release at its epoch

**Serves:** deviation DEPL-dShippedRelease-123

- **Departs from:** `DEPL-dShippedRelease-123@rev-5` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** S4 exits 0 when a released record stands at the epoch asked, by a walk of its own in the driver, and S5 passes on that exit. Section 4 says no landed act answers the question.
- **After:** `read_handovers` is the one reader of a lease history. S5 passes only where the record naming this landing is a release at the epoch the field states. `--lease released build <slug> <n>` is a thin act over the same reader, exit 0 naming the landing handed over at that epoch, 1 where none was, 2 where the lease or a record naming a landing does not read.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-95 ends the release of a hand-over on a line that names the landing. A release by hand, or the hand-over of another landing at the same epoch, would have borne out a value written raw, with the unit leases and the mail of a run still there.
- **Evidence:** `tools/loop/deploy_items.py#read_handovers`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-123
- **Made-by:** lease-dShippedRelease
- **Origin:** written
