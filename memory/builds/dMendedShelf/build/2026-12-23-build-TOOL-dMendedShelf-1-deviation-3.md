# TOOL-dMendedShelf-1 deviation 3 — the replay's four newly refused commands, each a write outside every scratch root

**Serves:** deviation TOOL-dMendedShelf-1

- **Departs from:** `TOOL-dMendedShelf-1@rev-2` [6. Acceptance criteria, AC4]
- **Hand-off:** spec-to-code
- **Before:** TOOL-dBoundRoles-94's accept line asks that the edited scan refuse no command of the node's recorded replay the BASE copy admits
- **After:** the replay of 684472 distinct recorded commands on 2026-12-23 moves 6 from admitted to refused, 0 the other way, 0 new throws; 2 are admitted again under the temp root of the session that recorded them, an older TEMP than this session's, and 4 stay refused for a write the shell makes outside every scratch root: > /tmp/x hidden at BASE by the apostrophe of a comment reading tC's original claim; > /tmp/blk.txt hidden by the apostrophe of a comment reading the template's declaration; cp to /tmp/a.k and /tmp/b.k hidden by the backslash-escaped double quotes of a nested "$(bash -c "$(awk ...)" ...)" the walk now reads; touch $HOME/.ssh/config hidden by an unescaped node's inside a python heredoc that closes the outer bash -c single quote, as bash does
- **Cause:** builder discovery
- **Reason:** S5 and AC4 at rev-2 admit a refusal whose newly read target is a write the shell itself makes outside every scratch root and ask each listed here with its target and the spelling that hid it; keeping the four admitted would keep the old quote pairing for checkCommand alone, the intersection of two readings
- **Evidence:** `tools/hooks/scratch-guard.js#readCommandWalk`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-1
- **Made-by:** lease-dMendedShelf
- **Origin:** written
