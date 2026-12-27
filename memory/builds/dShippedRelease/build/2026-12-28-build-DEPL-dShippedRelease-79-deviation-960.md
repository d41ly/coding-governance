# DEPL-dShippedRelease-79 deviation 960 — S1, S2 and S3 stood already, so deploy_items.py is not edited

**Serves:** deviation DEPL-dShippedRelease-79

- **Departs from:** `DEPL-dShippedRelease-79@rev-3` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names `tools/loop/deploy_items.py` for S1, S2 and S3.
- **After:** That file is unchanged. The pass adds the three case names of section 6 with a reading for each criterion, one of the walk that a refused trigger stops, and what `unfired` and `pending` mean on the help page.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-60 built the initial value, the one writer of `pending` and the close line with its own first step, and recorded it in its deviation 934. Every reading of this pass held over that code as it stood.
- **Evidence:** `tools/loop/deploy_items.py#LANDING_UNSET`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-79
- **Made-by:** lease-dShippedRelease
- **Origin:** written
