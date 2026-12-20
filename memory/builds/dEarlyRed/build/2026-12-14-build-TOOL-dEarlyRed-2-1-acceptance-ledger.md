# TOOL-dEarlyRed-2 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-2
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-2

No merge bar, self-test suite or gate leg ran in this pass. The builder built the pass in its pass tree and stopped
short of the commit, because closing the spec needs this ledger, which was outside its declared write set. The main
loop applied its saved patch at `9079772d`, then re-ran each probe below itself in this tree on 2026-12-14 before
committing. The arm's `New arm:` line of §7 is owed its observation at the main loop's VERIFYING suite run.

**Evidences:** TOOL-dEarlyRed-2
- AC1 — `BUDGET WARN` — `python -B tools/roles/handoff.py roster` exited 0, its stderr held no `BUDGET WARN` line, `awk 'length > 200'` over its stdout printed nothing, and its two longest lines measured 187 and 196 characters, DERIVED from the run.
- AC2 — `handoff.print_roster("memory")` — with `roles_lib.read_cap_answer` patched to `(200, "refuse", "fixture")`, `handoff.print_roster("memory")` raised nothing and printed one line per `.agent.md` file of `tools/roles/agents/`, both counts DERIVED from the run.
- AC3 — `AGENTS.md:1` — each of the two `git grep -c` probes printed `AGENTS.md:1`, the third grep over `AGENTS.md` and both gov-tester files printed nothing, and `render_agents.py --check` exited 0.
- AC4 — `tomllib` — the grep for the literal tag count printed nothing, and `tomllib` reads the tag set at `tools/roles/adopt-roles.test.sh@95fe11d7:1733`, inside arm 31's program.
- AC5 — `evidence` — the `report` helper at `tools/roles/adopt-roles.test.sh@95fe11d7:1713` prints the `evidence` lines after a case's `0` line, and arm 31's ac4b and ac6a cases call it at lines 1768 and 1773.
