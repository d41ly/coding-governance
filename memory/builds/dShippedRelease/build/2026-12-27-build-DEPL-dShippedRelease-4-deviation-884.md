# DEPL-dShippedRelease-4 deviation 884 — a wait the owner holds is not declared again

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S13]
- **Hand-off:** spec-to-code
- **Before:** S13 has a wake with the term still open declare the wait again with the seconds left.
- **After:** `write_core_wait` declares nothing over a wait that reads `raised` once its seconds are over. It says that the owner holds it. A raised ceiling gives seconds again, and the wait is declared again.
- **Cause:** builder discovery
- **Reason:** A wait declared again with no seconds is raised at the next sweep, and so at every one after it.
- **Evidence:** `tools/loop/deploy_items.py#write_core_wait`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
