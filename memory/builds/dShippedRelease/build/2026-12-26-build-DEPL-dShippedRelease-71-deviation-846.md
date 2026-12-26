# DEPL-dShippedRelease-71 deviation 846 — the help pages and the loop kit's README state the exits, and are not among the files touched

**Serves:** deviation DEPL-dShippedRelease-71

- **Departs from:** `DEPL-dShippedRelease-71@rev-3` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The files touched are the two programs, and section 5 reads user docs as not needed.
- **After:** `help/loop.md`, `help/runtime.md` and `tools/loop/README.md` move too: how a build leaves the queue, what `leave-queue` does, the paused build passed over and the outcome `turn-ceiling`.
- **Cause:** builder discovery
- **Reason:** `help/runtime.md` named `owner-item` as the outcome of `landing-turn`, which this unit makes false, and `help/loop.md` states what the queue passes over. DEPL-dShippedRelease-106 S70 and S71 ask the same of `help/loop.md`.
- **Evidence:** `tools/runtime/waits.py#run_turn_ceiling`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-71
- **Made-by:** lease-dShippedRelease
- **Origin:** written
