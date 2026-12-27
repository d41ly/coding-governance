# TOOL-aProppedDoor-3 deviation 41 — the wait ends with exit 2 where a mark is refused behind a fetch that answered

**Serves:** deviation TOOL-aProppedDoor-3

- **Departs from:** `TOOL-aProppedDoor-3@rev-3` [§4 Waking the session]
- **Hand-off:** spec-to-code
- **Before:** a refusal of the reader does not end the wait: it is said once, and the next look goes on.
- **After:** the wait goes on after a refusal only while its last fetch failed. Behind a fetch that answered, a refusal at two looks running ends it, exit 2 with the repair text, since the ref was rewritten and no later record can meet the mark.
- **Cause:** builder discovery
- **Reason:** item 5 of round 3: after a rewrite of the attendance ref the wait ran to flow.wait-ceiling and never woke the session. The review asked for the first refusal to end it; one can be a git call that failed once, which the spec names as a class.
- **Evidence:** tools/runtime/lifecycle.py#run_wait
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
