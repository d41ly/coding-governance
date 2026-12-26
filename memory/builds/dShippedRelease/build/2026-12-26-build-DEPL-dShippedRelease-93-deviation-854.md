# DEPL-dShippedRelease-93 deviation 854 — three pages state who leaves the landing queue, so they change with it

**Serves:** deviation DEPL-dShippedRelease-93

- **Departs from:** `DEPL-dShippedRelease-93@rev-3` [5, user docs]
- **Hand-off:** spec-to-code
- **Before:** Section 5 reads user docs N/A, no surface a reader of help/ meets, and section 4 lists no page.
- **After:** `help/loop.md` and `help/landing.md` state that a landed build leaves the queue and what the lander prints where the row could not be written, and `tools/loop/README.md` states the row, its scope and the verb.
- **Cause:** builder discovery
- **Reason:** The loop page counts the ways a running build leaves the queue, which this unit makes one more, and the lander now prints two lines an operator reads.
- **Evidence:** `tools/push-main.sh#write_landed_exit`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-93
- **Made-by:** lease-dShippedRelease
- **Origin:** written
