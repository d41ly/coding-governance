# DEPL-dShippedRelease-100 deviation 802 — one deleted script gets a row, because no live spec names the other

**Serves:** deviation DEPL-dShippedRelease-100

- **Departs from:** `DEPL-dShippedRelease-100@rev-4` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** S1 gives each of the two scripts that unit 10 S9 deletes a row, and the join of section 4 and S4 give none to a path no live spec names.
- **After:** `tools/check-kit-versions.sh` has a row and `tools/memory-tree/check-verdict-epoch.sh` has none.
- **Cause:** builder discovery
- **Reason:** no live spec names the second script in its acceptance section, so a row for it would print as `ENDED` and red the leg by S4.
- **Evidence:** `memory/project/ended-legs.txt` and `tools/check-spec-tokens.py#read_ended_row`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-100
- **Made-by:** lease-dShippedRelease
- **Origin:** written
