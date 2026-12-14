# TOOL-dEarlyRed-7 deviation 5 — the two ref updates are set_branch, not move_branch

**Serves:** deviation TOOL-dEarlyRed-7

- **Departs from:** `TOOL-dEarlyRed-7@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the inventory names the function holding the two ref updates move_branch
- **After:** the function is set_branch in tools/unattended/replay.py and in symbols.json; its behaviour is the spec's two update-ref calls
- **Cause:** builder discovery
- **Reason:** `move` is not a verb the lexicon declares (lexicon.py --suggest move_branch refuses it as a scoping question), so the spelled name would red the naming predicate P1; `set` is declared and names what the function does, setting two refs
- **Evidence:** .lexicon.conf@0042a99b:795
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-7
- **Made-by:** lease-dEarlyRed
