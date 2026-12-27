# TOOL-aProppedDoor-3 deviation 31 — the owner's record follows a hold in the order of the attendance ref, and no two clocks are compared

**Serves:** deviation TOOL-aProppedDoor-3

- **Departs from:** `TOOL-aProppedDoor-3@rev-2` [§4 Leaving the hold, §4 Alternatives rejected, §6 AC4]
- **Hand-off:** spec-to-code
- **Before:** a record releases an attend hold when its written-utc is at or after held-at; comparing the tip of the ref at the hold with today's was rejected as covering only a clock that runs behind.
- **After:** the hold asks the remote for the ref's tip with attendance --tip, records it as the fact attendance-tip and prints it after --since; the reader then counts only records that commit does not hold. A UTC instant is still read by the stamp, for a hold with no such fact. A remote that does not answer refuses the hold at check 55. The rejected alternative is the one built, since the stamps also fail where the owner's clock runs ahead.
- **Cause:** builder discovery
- **Reason:** item 5 of round 1: a record written before the hold on a node whose clock ran ahead released it with no answer from the owner.
- **Evidence:** tools/runtime/lifecycle.py#read_owner_records
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-2
- **Made-by:** lease-aProppedDoor
- **Origin:** written
