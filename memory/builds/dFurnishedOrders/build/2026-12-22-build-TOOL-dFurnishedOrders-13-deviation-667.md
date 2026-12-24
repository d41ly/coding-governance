# TOOL-dFurnishedOrders-13 deviation 667 — the card check passes over the not-installed cell

**Serves:** deviation TOOL-dFurnishedOrders-13

- **Departs from:** `TOOL-dFurnishedOrders-13@rev-3` [S2]
- **Hand-off:** spec-to-code
- **Before:** The append writes a cell naming TOOL-dTotalRecall-14, and the card check is not mentioned
- **After:** The card check blanks that one line before it reads citations
- **Cause:** builder discovery
- **Reason:** The check resolves every id a stored card cites, and no adopter's tree defines that one, so every card with a kickoff would fail its check
- **Evidence:** `skills/session-kickoff/manifest-check.sh#check_card`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-13
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
