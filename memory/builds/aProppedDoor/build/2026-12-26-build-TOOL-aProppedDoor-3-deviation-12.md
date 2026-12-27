# TOOL-aProppedDoor-3 deviation 12 — the breakpoint list names the gates that wait for a confirmation on a line of its own

**Serves:** deviation TOOL-aProppedDoor-3

- **Departs from:** `TOOL-aProppedDoor-3@rev-1` [§4 The owner's confirmation]
- **Hand-off:** spec-to-code
- **Before:** derive_breakpoints marks each gate that attendance places, and nothing says how another process reads the mark.
- **After:** the list prints one line, breakpoints: confirm · tags, while such a gate is held, and attend --confirm and check 82 both read it.
- **Cause:** builder discovery
- **Reason:** a gate that autonomy placed first keeps its cause, so its own line does not show that a confirmation releases it, and two readers would each have to derive that.
- **Evidence:** `tools/loop/breakpoints.py#read_confirmation`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
