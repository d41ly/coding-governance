# DEPL-dShippedRelease-103 deviation 857 — a help page and the loop kit's README state the re-entry and the kept place, and are not among the files touched

**Serves:** deviation DEPL-dShippedRelease-103

- **Departs from:** `DEPL-dShippedRelease-103@rev-3` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The one file touched is `tools/loop/deploy_items.py`, and section 5 reads user docs as not needed.
- **After:** `help/loop.md` and `tools/loop/README.md` move too: a tree that left joins again at the end, and a landing the queue could not judge keeps its place.
- **Cause:** builder discovery
- **Reason:** The README stated both older behaviours, a crash writing the row among them, which this unit makes false, and `help/loop.md` tells a reader what a refused landing does.
- **Evidence:** `tools/loop/deploy_items.py#write_refused_exit`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-103
- **Made-by:** lease-dShippedRelease
- **Origin:** written
