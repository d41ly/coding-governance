# DEPL-dShippedRelease-50 deviation 819 — the withdrawn row reads the run branch's record where one is published

**Serves:** deviation DEPL-dShippedRelease-50

- **Departs from:** `DEPL-dShippedRelease-50@rev-4` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** the row holds where `read_withdrawn_parents` maps the slug to a text, or where the tip's run record reads `phase: ABORTED`.
- **After:** the row holds where `check_parent_ended` does, or where the record `read_parent_run` answers reads `phase: ABORTED` under any halt code: the run branch's copy where one is published, else the tip's.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-11 split `read_withdrawn_parents`, which takes the dependent build, into functions this read calls, and a tip record aborted before a newer build run published its own would answer withdrawn for a live run, which the goal reads as held.
- **Evidence:** `tools/loop/deploy_items.py#derive_parent_state`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-50
- **Made-by:** lease-dShippedRelease
- **Origin:** written
