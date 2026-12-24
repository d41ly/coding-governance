# TOOL-dFurnishedOrders-5 deviation 626 — the context line is a diff review's alone

**Serves:** deviation TOOL-dFurnishedOrders-5

- **Departs from:** `TOOL-dFurnishedOrders-5@rev-5` [scope]
- **Hand-off:** spec-to-code
- **Before:** S5 puts the VERIFIER CONTEXT line in every finder and skeptic brief under cold, while section 4 says cold changes no spec-audit prompt.
- **After:** the line and the review key's verifierContext field are written on the diff kind only, and a spec audit's prompts are the same under cold and warm.
- **Cause:** builder discovery
- **Reason:** the two statements cannot both hold; AC6 observes a diff review, and a spec audit is handed no commit messages to withhold.
- **Evidence:** `tools/workflows/tier2-review.template.js#renderIntent`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-5
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
