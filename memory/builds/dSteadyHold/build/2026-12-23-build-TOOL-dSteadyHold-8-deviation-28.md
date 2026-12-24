# TOOL-dSteadyHold-8 deviation 28 — the bodies cite SKILL.md by path, since AGENTS.md is ambiguous

**Serves:** deviation TOOL-dSteadyHold-8

- **Departs from:** `TOOL-dSteadyHold-8@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S2 says the health cell's rule reaches K2 AC11 and F9, and S4 lists F1 and KQ AC4 unclassed
- **After:** every body in the suite cites skills/session-kickoff/SKILL.md by its whole path, where it cited AGENTS.md by basename
- **Cause:** builder discovery
- **Reason:** the tree tracks a second AGENTS.md under the govkit fixtures, so the basename citation is annotated ambiguous and those arms stay red with S2 alone
- **Evidence:** skills/session-kickoff/manifest-check.test.sh#render_task_section
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-8
- **Made-by:** lease-dSteadyHold
- **Origin:** written
