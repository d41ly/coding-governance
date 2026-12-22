# TOOL-dFurnishedOrders-6 deviation 756 — the wiring is a dispatcher pack

**Serves:** deviation TOOL-dFurnishedOrders-6

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-5` [S8, AC9]
- **Hand-off:** spec-to-code
- **Before:** The settings file holds a `PreToolUse` entry of matcher `Read, Grep, Bash` naming the hook.
- **After:** The settings file holds the runtime dispatcher's `PreToolUse` entry, and `.claude/hook-packs.json` holds the pack with that matcher and command.
- **Cause:** builder discovery
- **Reason:** The merger renders every pack behind the dispatcher since the runtime kit's dispatcher landed; the wiring check reports the pack wired. The dispatcher drops the stderr of a pack that exits 0, so the `warn` line reaches the record and no reader of the session.
- **Evidence:** `.claude/hook-packs.json#answered-calls`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-6
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
