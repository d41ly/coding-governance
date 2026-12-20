# TOOL-dLightToll-6 deviation 2 — the files-touched list omits the acceptance ledger, the shell-role row and the suite's budget row

**Serves:** deviation TOOL-dLightToll-6

- **Departs from:** `TOOL-dLightToll-6@rev-1` [4. Design, Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the hook, its suite, help/annotations.md and memory/map/generated/symbols.json
- **After:** the pass also writes this unit's acceptance ledger, which holds the AC7 timings, and two shared rows are left to the close: the suite's row in memory/project/shell-role.txt, 96 code lines against the 167 the suite now holds, and its row in tools/run-gates/selftest-budgets.txt, whose 110 s estimate predates the new arms (PINNED, node d, 2026-12-20)
- **Cause:** builder discovery
- **Reason:** the arms S6 asks for add shell lines to a file whose ledger row only shrinks, AC8 admits no other file under tools/, and other passes of the build may run beside this one, so a shared ledger is the main loop's to widen
- **Evidence:** `memory/project/shell-role.txt`, `tools/run-gates/selftest-budgets.txt`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-6
- **Made-by:** owner
- **Origin:** written
