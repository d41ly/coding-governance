# DEPL-dShippedRelease-136 deviation 1062 — a failed read of a record's commit is asked again and says what git said

**Serves:** deviation DEPL-dShippedRelease-136

- **Departs from:** `DEPL-dShippedRelease-136@rev-4` [2, 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The spec says nothing of how the landing record and the core verdict are read.
- **After:** Both ask read_record_message: git is asked twice where the same call's fetch named the commit, once otherwise, and a read that failed prints git's exit and its last line. No line says that the commit is not here.
- **Cause:** builder discovery
- **Reason:** The brief puts the ask DEPL-dShippedRelease-165 on this unit, and a red of the leg at the close would send its reader after the wrong thing.
- **Evidence:** `tools/loop/deploy_items.py#read_record_message`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-136
- **Made-by:** lease-dShippedRelease
- **Origin:** written
