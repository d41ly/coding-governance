# TOOL-aUntrackedPacket-1 deviation 5 — an answer is what the command declares, and the packets go last

**Serves:** deviation TOOL-aUntrackedPacket-1

- **Departs from:** TOOL-aUntrackedPacket-1@rev-1 [4. Design / The re-pin]
- **Hand-off:** spec-to-code
- **Before:** a pair is unmeasured on a time limit, a traceback, exit 2, a nonzero exit with an empty stdout or a missing packet, and the graded commands of a phase run in one batch
- **After:** each graded command also declares the exits that mean it measured something and the opening of what it then prints, and any other outcome is unmeasured; the packet checks of a phase run as a batch of their own, and their packets are deleted once that batch has ended
- **Cause:** review finding
- **Reason:** items H1 and M2 of the round 1 diff review: open.py and schedule.py print a refusal on stdout and exit 1, so two equal refusals read as the same; and a packet deleted while a departures report lists its folder ends that report in a traceback
- **Evidence:** check_outcomes of packet.py at 36c4a2ea80, called on two equal outcomes with exit 1 and the stdout open: refused: x, returned same; arm CP13 of tools/chain-packet.test.sh holds each rule and the shared folder
- **Risk:** editorial
- **Approver:** author, the gov-builder fix pass of aUntrackedPacket under build.divergence proceed-recorded
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aUntrackedPacket-1
- **Made-by:** owner
- **Origin:** written
