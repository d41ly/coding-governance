# TOOL-aUntrackedPacket-1 deviation 4 — a re-pin also grades the instruments that load the moved one

**Serves:** deviation TOOL-aUntrackedPacket-1

- **Departs from:** TOOL-aUntrackedPacket-1@rev-1 [4. Design / The re-pin]
- **Hand-off:** spec-to-code
- **Before:** the table of graded commands gives each instrument its own outputs beside packet.py --check, and packet.py and bare-ids.py none more
- **After:** derive_graded_commands gives each instrument its own outputs and those of every instrument that loads it, directly or through another: bare-ids.py its plain and --opened runs, deviations.py --report per live build, asbuilt.py --check and open.py's two; carries.py its own two and the same loaders; deviations.py its report, asbuilt.py --check and open.py's two; asbuilt.py and schedule.py their own and open.py's two; packet.py open.py's two; open.py its own two
- **Cause:** review finding
- **Reason:** item H2 of the round 1 diff review: a change to read_asks in bare-ids.py alters the departures report while every packet stays byte-identical, so the spec's table lets a changed grader read as the same
- **Evidence:** derive_graded_commands of packet.py at 36c4a2ea80, called for bare-ids.py, returned packet.py --check alone; arm CP13 of tools/chain-packet.test.sh holds the corrected table and derives the loads between the instruments
- **Risk:** editorial
- **Approver:** author, the gov-builder fix pass of aUntrackedPacket under build.divergence proceed-recorded
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aUntrackedPacket-1
- **Made-by:** owner
- **Origin:** written
