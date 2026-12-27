# DEPL-dShippedRelease-59 deviation 899 — a build that left the queue is enqueued at the call too, unless the default branch holds the HEAD that asked

**Serves:** deviation DEPL-dShippedRelease-59

- **Departs from:** `DEPL-dShippedRelease-59@rev-5` [2, S2]
- **Hand-off:** spec-to-code
- **Before:** A slug with no entry that S1 does not admit is enqueued at the call.
- **After:** A slug with no standing entry is enqueued at the call. One whose every entry left by an exit row is enqueued again too, unless the default branch already holds the HEAD that asked, so a landed build is not put back.
- **Cause:** builder discovery
- **Reason:** An entry that left holds no place, so its build would wait on a row nobody wrote, and DEPL-dShippedRelease-103 lets a tree that left join again, but the exit row of a landing has to stand.
- **Evidence:** `tools/loop/deploy_items.py#test_queue_entry_owed`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-59
- **Made-by:** lease-dShippedRelease
- **Origin:** written
