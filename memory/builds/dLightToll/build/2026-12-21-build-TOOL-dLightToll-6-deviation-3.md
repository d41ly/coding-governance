# TOOL-dLightToll-6 deviation 3 — the fix pass also grows the suite's fork-site row

**Serves:** deviation TOOL-dLightToll-6

- **Departs from:** `TOOL-dLightToll-6@rev-3` [4. Design, Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** two shared rows are left to the close: the suite's row in memory/project/shell-role.txt and its row in tools/run-gates/selftest-budgets.txt
- **After:** a third shared row is left to the close as well: the suite's `pure-fn-subst` row in memory/project/spawn-idiom-sites.txt, which the AC9 arm's one `read_kept_path` command substitution raises from 2 sites to 3 (PINNED, node d, 2026-12-21)
- **Cause:** builder discovery
- **Reason:** the pass legs over 972208f67a found the fork-site scan at 3 against the row's 2; the main loop widened it in widen-10, beside the shell-role row in widen-9
- **Evidence:** `memory/project/spawn-idiom-sites.txt`, `memory/builds/dLightToll/build/2026-12-21-build-TOOL-dLightToll-6-widen-10.md`
- **Risk:** additive
- **Approver:** author, the main loop of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-6
- **Made-by:** owner
- **Origin:** written
