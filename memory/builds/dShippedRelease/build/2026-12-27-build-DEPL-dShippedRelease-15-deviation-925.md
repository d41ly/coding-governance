# DEPL-dShippedRelease-15 deviation 925 — a pick ends at the newest recorded commit, and a halt ends with an answer

**Serves:** deviation DEPL-dShippedRelease-15

- **Departs from:** `DEPL-dShippedRelease-15@rev-8` [2, S6 and S10]
- **Hand-off:** spec-to-code
- **Before:** The pick takes the newest green landed commit the environment lacks, and refuses the environment while its release-halted item is open.
- **After:** The walk stops at the newest commit with a release record in the environment, whatever its outcome. Where that record reads halted the environment is refused until the item is answered resume, an item answered keep-halted, by the owner or by silence, holding it as an open one does.
- **Cause:** builder discovery
- **Reason:** Going on past a commit that failed or was refused would promote an older one over it, which the design record calls superseded. And silence takes keep-halted, so reading only the open state would promote into a halted environment on silence, against F9.
- **Evidence:** `tools/integrations/release.py#read_pick_candidate`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-15
- **Made-by:** lease-dShippedRelease
- **Origin:** written
