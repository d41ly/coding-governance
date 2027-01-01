# TOOL-aStraightErrand-1 deviation 1 — the builder's first bullet loses its order to stage by name

**Serves:** deviation TOOL-aStraightErrand-1

- **Departs from:** TOOL-aStraightErrand-1@rev-2 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The role text: the verify bullet keeps its first sentence and its last, and the commit bullet goes
- **After:** The words `Stage by name` left the first bullet too, since the new text tells the builder to run no `git add`
- **Cause:** builder discovery
- **Reason:** The two orders could not both be obeyed
- **Evidence:** tools/roles/agents/gov-builder.agent.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-1
- **Made-by:** lease-aStraightErrand
- **Origin:** written
