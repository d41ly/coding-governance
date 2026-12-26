# TOOL-aProppedDoor-3 deviation 14 — the hold is handed the placeholder id, and its row prints the text the spec asks for

**Serves:** deviation TOOL-aProppedDoor-3

- **Departs from:** `TOOL-aProppedDoor-3@rev-1` [§4 The held opening]
- **Hand-off:** spec-to-code
- **Before:** run_hold is handed, in place of a reaped job, the text no keepalive was made.
- **After:** run_hold is handed the placeholder id as the reaped job, and the hold row prints no keepalive was made for it.
- **Cause:** builder discovery
- **Reason:** a reaped id must equal the keepalive the record names, and the --hold call that a stopped opening prints for the session has to pass that same test.
- **Evidence:** `tools/unattended/unattended.sh#run_hold`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
