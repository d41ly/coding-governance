# TOOL-aProppedDoor-7 deviation 2 — a refused tick over a live supervisor still names the supervisor

**Serves:** deviation TOOL-aProppedDoor-7

- **Departs from:** `TOOL-aProppedDoor-7@rev-1` [Design]
- **Hand-off:** spec-to-code
- **Before:** the driver is read from the lines the tick printed alone, so any other line answers session
- **After:** where that answer is session, run_build asks read_live_supervisor too, and a live supervisor keeps the supervisor line and no marker is written; the plant session-drives holds a case for it
- **Cause:** builder discovery
- **Reason:** a tick that refuses before it looks, as over a conf it cannot read, prints no supervisor line while the supervisor may be alive; the goal asks for a line that is true, and the line would name the session as a second driver. The plant start alone therefore no longer goes red when live is read as no start; the AC3 case of the plant session-drives does
- **Evidence:** `tools/runtime/run.py#run_build`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-7
- **Made-by:** lease-aProppedDoor
- **Origin:** written
