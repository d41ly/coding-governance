# TOOL-dFurnishedOrders-22 deviation 763 — the merged reviewer carries the reviewer slots

**Serves:** deviation TOOL-dFurnishedOrders-22

- **Departs from:** `TOOL-dFurnishedOrders-22@rev-3` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** The index entries of `gov-spec-reviewer` and `gov-diff-reviewer` each carry their one slot, and the arm covers the verifier entries of both
- **After:** `gov-reviewer` alone carries `input:spec` and `input:diff`, the row the design table gives the merged reviewer, and the arm pins its entry with those of the skeptic and the tester
- **Cause:** builder discovery
- **Reason:** The two reviewers were merged into one role before this pass, so neither named entry exists
- **Evidence:** `tools/roles/agents/gov-reviewer.agent.md`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-22
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
