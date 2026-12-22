# TOOL-dFurnishedOrders-23 deviation 769 — the merged reviewer answers both reviewer criteria

**Serves:** deviation TOOL-dFurnishedOrders-23

- **Departs from:** `TOOL-dFurnishedOrders-23@rev-3` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC1 and AC2 pipe payloads of `gov-spec-reviewer` and `gov-diff-reviewer`, and AC2 refuses the second its `input:spec`
- **After:** `gov-reviewer` runs its reads of `input:spec` and of `input:diff`, and the refused criterion is observed on `gov-tester`, whose `input:spec` is off its `subject-reads`
- **Cause:** builder discovery
- **Reason:** The two reviewers were merged before this pass, and the merged entry lists both slots as its subject, so the tester is the verifier that still holds a criterion slot
- **Evidence:** `tools/roles/agents/gov-tester.agent.md`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-23
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
