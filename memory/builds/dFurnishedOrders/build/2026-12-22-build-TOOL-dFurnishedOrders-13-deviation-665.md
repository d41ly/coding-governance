# TOOL-dFurnishedOrders-13 deviation 665 — the composed cell is lifted after the annotation

**Serves:** deviation TOOL-dFurnishedOrders-13

- **Departs from:** `TOOL-dFurnishedOrders-13@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** The map check runs before the annotation and lifts the cell out of the body
- **After:** The check still refuses before the annotation, and the lift runs over the annotated body, so a miss keyed to a lifted row travels with the cell
- **Cause:** builder discovery
- **Reason:** The notes are keyed by the body's line numbers, so a lift before them would put every later note under the wrong row; TOOL-dFurnishedOrders-30 S7 names the same defect
- **Evidence:** `skills/session-kickoff/manifest-check.sh#add_card_body`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-13
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
