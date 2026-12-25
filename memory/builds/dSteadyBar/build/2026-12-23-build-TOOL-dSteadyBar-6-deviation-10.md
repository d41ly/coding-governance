# TOOL-dSteadyBar-6 deviation 10 — arm 39's prepare half reds on the missing refusal text, not on its receipt

**Serves:** deviation TOOL-dSteadyBar-6

- **Departs from:** `TOOL-dSteadyBar-6@rev-1` [6. Acceptance criteria, AC4]
- **Hand-off:** spec-to-code
- **Before:** a lander copy that drops the snapshot refusal falls through to the walk, whose receipt then names planted-walk
- **After:** the arm as designed; on that copy the attended half reads land-receipt=walked, and the prepare half reads receipt=unwalked and reds on the absent refusal text alone
- **Cause:** builder discovery
- **Reason:** under the same TMPDIR the regeneration after the walk fails too, and its refusal checks the branch out again, which takes the walked receipt away
- **Evidence:** tools/push-main.sh#write_prepared_merge
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-6
- **Made-by:** lease-dSteadyBar
- **Origin:** written
