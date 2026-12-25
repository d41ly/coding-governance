# TOOL-aUntrackedPacket-1 deviation 9 — the render command shows that rows filed after the opening are kept

**Serves:** deviation TOOL-aUntrackedPacket-1

- **Departs from:** TOOL-aUntrackedPacket-1@rev-3 [4. Design / The re-pin]
- **Hand-off:** spec-to-code
- **Before:** the After of deviation 8 says that the render command of open.py prints what add_owed_rows makes of the owed backlog that render_owed_backlog renders, with the last ask row and the last SEV row of the opening cut from it, so that text holds no line the opening did not write
- **After:** the render command puts one fixed line, `- a later ask`, where the last ask row is cut and another, `- a later SEV row`, where the last SEV row is cut, and prints what add_owed_rows makes of that text; the rest of deviation 8 stands
- **Cause:** review finding
- **Reason:** item R5-H1 of the round 5 diff review: over a text of the opening's own rows alone, a version of add_owed_rows that drops or moves the rows others filed after the opening printed the same bytes, so a re-pin would have moved the pin as the same, and the next open.py --write that adds a row would have deleted those rows
- **Evidence:** over a scratch copy of fixture T of tools/chain-packet.test.sh, the render command read a version of add_owed_rows that returns render_owed_backlog, and one that adds the lacked rows at the end of their section, as same on the packet.py of 5310d7cffd and as different on this commit's; with one older SEV row of the committed owed backlog edited it read same on both
- **Risk:** stricter
- **Approver:** author, the gov-builder fifth fix pass of aUntrackedPacket under build.divergence proceed-recorded
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aUntrackedPacket-1
- **Made-by:** owner
- **Origin:** written
