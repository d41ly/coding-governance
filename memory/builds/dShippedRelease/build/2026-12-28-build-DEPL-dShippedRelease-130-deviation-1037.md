# DEPL-dShippedRelease-130 deviation 1037 — the two writers take the signatures the hand-off to DEPL-dShippedRelease-144 states

**Serves:** deviation DEPL-dShippedRelease-130

- **Departs from:** `DEPL-dShippedRelease-130@rev-4` [2 S1 S2 S4]
- **Hand-off:** spec-to-code
- **Before:** S1 states render_landing_record(units, base, sha, round, verdict, body) and S2 write_reason_record(sha, reason, ref, root), which takes the pin's base itself. The hand-off to DEPL-dShippedRelease-144 states a title, a base, and a walk that leaves run_selftest out by name.
- **After:** The signatures of the hand-off: the title and the base are arguments, the verb reads the pin and the writer reads none. The walk leaves nothing out, since the selftest spells no heading: its plant is made at run time from the one the walk found.
- **Cause:** builder discovery
- **Reason:** The two halves of the spec disagree, and its revision log says that the hand-off carries the sentence this pass needs. An exclusion nobody needs would be a place for a second parser to stand.
- **Evidence:** `tools/loop/deploy_items.py#write_reason_record`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-130
- **Made-by:** lease-dShippedRelease
- **Origin:** written
