# DEPL-dShippedRelease-106 deviation 1318 — a shallow clone is refused only where it does not find the commit

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S52, 6 AC29]
- **Hand-off:** spec-to-code
- **Before:** A repository git calls shallow exits 2 first.
- **After:** It exits 2 where the commit is not found under the tip. A commit found there is contained, whatever was cut off, and keeps its class. The three faults are one plant, `outcome-shallow`.
- **Cause:** builder discovery
- **Reason:** Only the absence is unsure, and a job in a shallow checkout still reads the landing it stands on.
- **Evidence:** `tools/loop/deploy_items.py#read_landing_outcome`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
