# TOOL-dSettledFork-2 deviation 6 — the two kit copies of the direct check are repositories of their own

**Serves:** deviation TOOL-dSettledFork-2

- **Departs from:** `TOOL-dSettledFork-2@rev-2` [6. Acceptance criteria, AC2 AC3]
- **Hand-off:** spec-to-code
- **Before:** `$BASE_KIT` is a scratch directory holding the archive of the base tools, and AC3 runs a copy of the kit with no loop directory
- **After:** each copy was made under %TEMP% and given `git init`, and the direct check is otherwise the one the spec spells
- **Cause:** builder discovery
- **Reason:** In a copy outside any repository the slug grammar does not resolve, so check 1 refuses the fixture slug before the hand-off is reached, on the base and after alike.
- **Evidence:** `tools/unattended/lib-unattended.sh#load_slug_class`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-2
- **Made-by:** lease-dSettledFork
- **Origin:** written
