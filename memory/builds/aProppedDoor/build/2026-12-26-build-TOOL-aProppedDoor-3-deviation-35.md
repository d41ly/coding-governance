# TOOL-aProppedDoor-3 deviation 35 — a rewritten attendance ref answers no hold, and the wait outlasts a mark its clone cannot read yet

**Serves:** deviation TOOL-aProppedDoor-3

- **Departs from:** `TOOL-aProppedDoor-3@rev-2` [§4 Leaving the hold]
- **Hand-off:** spec-to-code
- **Before:** exit 2 of the reader means that the remote gave no answer, and a fetch that fails is the one thing the wait says and survives.
- **After:** the reader refuses, exit 2, wherever the cached ref does not descend from the marked commit, and says how the hold is then asked by its time: the attendance-tip line goes out of the run record and the owner attends again. The wait says that refusal once and goes on, as it does for a failed fetch. The review asked the message to say that the hold is taken anew, which a held run refuses at check 54.
- **Cause:** builder discovery
- **Reason:** items 3 and 5 of round 2: every record of a rewritten ref read as written after the hold, and a clone without the marked commit ended the wait at the first outage.
- **Evidence:** tools/runtime/lifecycle.py#read_owner_records
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
