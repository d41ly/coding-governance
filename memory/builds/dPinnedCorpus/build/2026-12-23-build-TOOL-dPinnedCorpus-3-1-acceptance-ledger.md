# TOOL-dPinnedCorpus-3 — acceptance ledger

**Serves:** journal TOOL-dPinnedCorpus-3
**Caused-by:** TOOL-dPinnedCorpus-3

One builder pass, commit `cf0c56e57d` over `bd3a356915`. No merge bar, no self-test suite and no gate
leg ran in it. The memory-recall kit selftest is a slow suite: its run is owed to the owner's typed
`slow suites:` opt-in, so its arm was observed red by the direct check below instead.

**Evidences:** TOOL-dPinnedCorpus-3
- AC1 — the AST probe printed `83 83 83 []` at the unit's head, and `83 80 81` naming the three arms at BASE.
- AC2 — the `check_provenance_chain` probe printed `chain ok` at the head; with the `81 -> 83` line removed and the pin at 83 it returned the chain-ends-at-81 failure.
- AC3 — `git show --name-only --format=` of the unit commit printed `tools/memory-recall/selftest.py` alone, and the `^[-+]@check` count printed 0.
- seen-red — `memory-recall kit selftest` — red `e0f261ed` — green `cf0c56e57d` — direct check, the suite run being owed: at e0f261ed the order list declares 80 of the 83 decorated arms, which main()'s assert reads as `80 arms declared, 83 ran` (remote run 51049694464); at cf0c56e57d the static probe reads 83 83 83 with none missing
