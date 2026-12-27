# DEPL-dShippedRelease-60 deviation 934 — a landing record's review starts at unfired, so pending is only this verb's own write

**Serves:** deviation DEPL-dShippedRelease-60

- **Departs from:** `DEPL-dShippedRelease-60@rev-4` [2 S1, 4]
- **Hand-off:** spec-to-code
- **Before:** S1 holds on `pending` with no `--trigger`, over a record whose `review` starts at `pending`, so a first walk would hold and no review would ever fire.
- **After:** The record starts at `unfired`, the word DEPL-dShippedRelease-79 F1 resolved, and only that value goes on to the breakpoint read and the trigger. `pending`, `disposed` and `not-placed` answer as S1 states. The close holds on `unfired` by that word. DEPL-dShippedRelease-79 S1 and S2, its close line in S3, and the arms of DEPL-dShippedRelease-80 S1 are built with it, for those units to find.
- **Cause:** builder discovery
- **Reason:** S1 says that only a `pending` of this verb's own write proves a fired trigger, and one word for both states cannot say it. A suffix on `pending` is the option that fork rejected. AC1 and AC2 both need a first run that fires.
- **Evidence:** `tools/loop/deploy_items.py#LANDING_UNSET`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-60
- **Made-by:** lease-dShippedRelease
- **Origin:** written
