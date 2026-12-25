# TOOL-aUntrackedPacket-1 deviation 8 — the render command reads no committed backlog, and the plain run reads HEAD

**Serves:** deviation TOOL-aUntrackedPacket-1

- **Departs from:** TOOL-aUntrackedPacket-1@rev-3 [4. Design / The re-pin]
- **Hand-off:** spec-to-code
- **Before:** the After of deviation 7 says that the render command of open.py prints what add_owed_rows makes of the committed owed backlog with the last ask row and the last SEV row of the opening cut from it, and names no ref for the plain run of deviations.py, which read memory/DECISIONS.md at origin/main
- **After:** the render command prints what add_owed_rows makes of the owed backlog that render_owed_backlog renders, with the same two rows cut from it, and reads no committed backlog; and the plain run of deviations.py, as a re-pin grades it, reads memory/DECISIONS.md at HEAD wherever the instrument asks for origin/main, and at any other ref as the instrument asks; the rest of deviation 7 stands
- **Cause:** review finding
- **Reason:** items R4-L1 and R4-L2 of the round 4 diff review: add_owed_rows refuses a committed backlog once an older opening row in it is edited, so every re-pin inside a live run would have read unmeasured; and the two sides of a compare run one after the other in a linked worktree, which shares origin/main with every session, so a fetch between them could make equal versions read different, where the detached HEAD is one commit for both
- **Evidence:** over a scratch copy of fixture T of tools/chain-packet.test.sh with one older SEV row of the owed backlog edited, the text of arm CP13 read the render command, compared with itself, as unmeasured on the packet.py of 1b9a16352a and as same on this commit's; and the stub of that arm received origin/main from the driver of 1b9a16352a and HEAD from this one, with the ref v1 as given from both
- **Risk:** editorial
- **Approver:** author, the gov-builder fourth fix pass of aUntrackedPacket under build.divergence proceed-recorded
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aUntrackedPacket-1
- **Made-by:** owner
- **Origin:** written
