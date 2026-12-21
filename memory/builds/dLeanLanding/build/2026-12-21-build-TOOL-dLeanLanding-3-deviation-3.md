# TOOL-dLeanLanding-3 deviation 3 — Files touched omits the kickoff re-stamp and the map render the commit needs

**Serves:** deviation TOOL-dLeanLanding-3

- **Departs from:** `TOOL-dLeanLanding-3@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists the runner, its suite, the factory, the run-gates README, govkit.py, the registry, the manifest, MERGE-BAR.md and the acceptance ledger, and nothing else.
- **After:** The pass commit also re-stamps last-audit in memory/guides/SESSION-KICKOFF.md and carries memory/map/generated/symbols.json re-rendered by gen_map.py --write, both inside the declared write set.
- **Cause:** builder discovery
- **Reason:** A commit touching tools/run-gates/run-gates.sh or tools/gate-legs.json is refused by the pre-commit hook unless it re-stamps the manifest-audit block, and gen_map.py --check read symbols.json stale after the suite gained a function, so neither path can be left out of the commit.
- **Evidence:** `tools/codebase-map/gen_map.py#main`, whose --check printed STALE for memory/map/generated/symbols.json on this tree, and the watch list of `memory/guides/SESSION-KICKOFF.md`'s manifest-audit block naming both files
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-3
- **Made-by:** lease-dLeanLanding
- **Origin:** written
