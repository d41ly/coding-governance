# DEPL-dShippedRelease-4 deviation 880 — one records landing carries one commit per writer

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S7, and 4]
- **Hand-off:** spec-to-code
- **Before:** S7 has one records-only commit hold the mailbox copies and the transition's copy, with the snapshot riding it.
- **After:** The mailbox copies are one `Pass: none` commit, and the snapshot and the transition each ride in the commit their own writer makes. One landing carries the three.
- **Cause:** builder discovery
- **Reason:** `loop_transition.py record` and the card's snapshot each commit alone and refuse a staged index, so no caller can put their records in a commit of its own.
- **Evidence:** `tools/loop/deploy_items.py#run_landing_records`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
