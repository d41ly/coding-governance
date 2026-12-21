# TOOL-dEarlyRed-4 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-4
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-4

No merge bar, self-test suite or gate leg ran in this pass. Every observation below is the builder's pass-time
probe on 2026-12-14 against a git fixture under `%TEMP%/er4`, cut from base `8de8eda22` and removed after, as its
return reports; the main loop wrote this ledger from that return when it committed the builder's saved pass. The
two `New arm:` lines of §7 are owed their RED-first observation at the close.

**Evidences:** TOOL-dEarlyRed-4
- AC1 — `gate-guard: granted` — at VERIFYING the base hook wrote no grant and the fixture's `ka.test.sh` exited 77; the new hook exited 0, printed `gate-guard: granted ka.test.sh to session s1`, the grant file held `<epoch>\ts1\tka.test.sh`, and the suite then ran under `CLAUDECODE=1`.
- AC2 — `phase: VERIFYING` — at `phase: VERIFYING` the suite of the untouched kit `kb` got no grant and exited 77.
- AC3 — `phase: BUILDING` — at `phase: BUILDING` the hook exited 2 naming `memory/builds/x/RUN.md`, and no grant file existed.
- AC4 — `exit 0` — `run-selftests.sh` at VERIFYING, and a session id `../x`, each exited 0 and wrote nothing.
- AC5 — `python -c` — every grant line matched the block's three-field grammar, and a four-field line with a path was refused.
- AC6 — `git grep` — found `writeTouchedSuiteGrants` in `gate-guard.js` and `symbols.json`, and `touched` in both docs; the spec's `admitTouchedSuites` is renamed by deviation 1, since the lexicon refuses `admit` as a verb. DERIVED
