# DEPL-dShippedRelease-71 deviation 842 — the queue's admission reads the owner's leave-queue answer and writes the exit

**Serves:** deviation DEPL-dShippedRelease-71

- **Departs from:** `DEPL-dShippedRelease-71@rev-3` [2, Scope S4]
- **Hand-off:** spec-to-code
- **Before:** The option `leave-queue` writes an exit row for the head; no actor is named, and the runtime kit only posts an answer.
- **After:** `check_landing_admitted` calls `write_owner_exit` when another build asks and the head has an item answered `leave-queue`; the exit is written with `why` `owner` and the queue read again. An answer is spent once. The item carries one line saying what the option does.
- **Cause:** builder discovery
- **Reason:** Without a reader the option is offered and clears nothing, which AC3 names as red. The actor and whose item it reads are those DEPL-dShippedRelease-106 S37 states. An answer read twice would take out each tree the build queues later.
- **Evidence:** `tools/loop/deploy_items.py#write_owner_exit`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-71
- **Made-by:** lease-dShippedRelease
- **Origin:** written
