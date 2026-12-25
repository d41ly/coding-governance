# TOOL-dMendedShelf-7 deviation 16 — the held run and its log line ride the ask's text, not its seen clause

**Serves:** deviation TOOL-dMendedShelf-7

- **Departs from:** `TOOL-dMendedShelf-7@rev-2` [4 The bound ask]
- **Hand-off:** spec-to-code
- **Before:** the ask carries a seen clause citing run 51049694464 and its held log line, PINNED to that run's log
- **After:** the ask's text names run 51049694464 at dcfa9270 and its held log line, and its seen clause is the locator `{prefix}/playbook/adopt-playbook.sh`@dcfa9270 with the suite's command, the shape TOOL-aCarriedStop-6 carries
- **Cause:** builder discovery
- **Reason:** a seen value is one locator and an optional run command, so a run id and a log line read as a malformed locator and the build index reds V13 on the row; AC2 greps the whole row, which still names both
- **Evidence:** tools/memory-tree/backlog.py#parse_seen
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-7
- **Made-by:** lease-dMendedShelf
- **Origin:** written
