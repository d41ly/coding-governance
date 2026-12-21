# TOOL-dSettledFork-1 deviation 2 — the status line and the next line follow a held or deferred unit

**Serves:** deviation TOOL-dSettledFork-1

- **Departs from:** `TOOL-dSettledFork-1@rev-2` [4. Design, What an open row holds]
- **Hand-off:** spec-to-code
- **Before:** the pick of the next item leaves out held and set-aside units; nothing is said of the two lines that name a unit from the unit lines alone
- **After:** the `next` field of `--status` takes the unit of the engine’s own `next —` line where one prints, and `render_next_line` never offers a set-aside unit for building
- **Cause:** builder discovery
- **Reason:** Both read the lowest step over every unit line, so a held unit would still be named as next on the status and checkpoint lines, and a build whose every unit is deferred would print READY - build it for one of them, which AC4 reds.
- **Evidence:** `tools/loop/position.py#render_next_line`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-1
- **Made-by:** lease-dSettledFork
- **Origin:** written
