# TOOL-aNarrowedTick-2 deviation 3 — a failed report logs its exit and none of the verb's text, and a posted item is logged as posted whatever the exit

**Serves:** deviation TOOL-aNarrowedTick-2

- **Departs from:** `TOOL-aNarrowedTick-2@rev-1` [4. Design / The tick]
- **Hand-off:** spec-to-code
- **Before:** step 3 asks exit 0 for the health event session-stopped, and step 4 gives session-stop-unreported the verb's last line on any other exit
- **After:** a line that opens mail — posted leaves session-stopped whatever the exit; session-stop-unreported is written only on a non-zero exit with nothing posted, its detail the slug and exited <rc>
- **Cause:** external
- **Reason:** H1 and M2 of the closing review's round 1: the last line of a failed fetch is the remote's URL, a credential in it included, and a verb that died after its post was logged as unreported
- **Evidence:** tools/runtime/resume-tick.sh#run_session_stop
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aNarrowedTick under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNarrowedTick-2
- **Made-by:** owner
- **Origin:** written
