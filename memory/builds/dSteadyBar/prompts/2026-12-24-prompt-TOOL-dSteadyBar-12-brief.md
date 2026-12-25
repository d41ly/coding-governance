**Serves:** research TOOL-dSteadyBar-12
**Caused-by:** 2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1

# Brief: TOOL-dSteadyBar-12, the closing review's promoted mediums and lows

## The prompt

> Go, no spec audit

— the owner, 2026-12-23, starting the attended build whose brief is `memory/builds/dSteadyBar/prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md`. This unit is that build's exit from its closing review: `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes every confirmed medium and low into one unit.

## The brief

### Goal
Author the spec of TOOL-dSteadyBar-12, order 12, Tier-2, base e0f261ed: one unit that closes the five mediums and two lows confirmed in `memory/builds/dSteadyBar/reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md`, so the profiler's foreign count and the census's bound hold in the cases the review broke, and every behaviour units 4 and 10 added has an arm that can fail.

### Items

1. M1: the profiler reads each admitted leg's job list beside the process scan it is joined with, on the worker, just before and just after it, and uses the union. A failed read is caught per leg there. A new arm covers a leg that ends while the scan is in flight.
2. M2: the bound on the census's `ps -ef` lives in the process that starts `ps`, so a hung `ps` ends however its caller is stopped. The caller keeps its own timed read. New arms stop the caller inside the bound with TERM and with KILL.
3. M3: a `failrows` case in the AC3 loop, a `ps` that prints this host's rows and then exits 1.
4. M4: the two sleep cases assert that every breached stub `ps` is gone and that one was logged. Its staged break is on the kill as item 2 leaves it.
5. M5: two canary arms for the promise that the runner writes no bytecode, one for the `govkit.py shipped` child and what it starts, one for the process-monitor spawns.
6. L1: an arm for the `JOB LIST UNREAD` line, built on the path as item 1 leaves it.
7. L2: the build README's sentence on the merge-loss arms is corrected in the commit that opens this unit; the spec records it as done and owes no code.
8. Each item's fix is the review's own, the class-level one where a skeptic judged the finder's fix instance-only. A departure is a fork with its reason.
9. Each new arm is on a `New arm:` line with its staged break, `FLOOR_ASSERTIONS` moves with the arms, and each suite's wall-clock ceiling is priced against what the arms add.
10. Every figure with a unit carries PINNED or DERIVED on its own line.

### Acceptance
Each of the review's seven items is closed by its own criterion: a probe or excerpt of the changed code reads the fixed behaviour, and the same probe over the tip the review read is red. A hung `ps` whose caller was stopped with TERM or KILL is gone once the bound has passed.

### Gates
The merge bar, at the owner's landing; the legs run-gates evidence, run-gates canary and measure-legs selftest. Held suites run only on the owner's typed `slow suites:` opt-in.

### Non-goals
The other unbounded `ps` reads of the runner, `remove_descendants`, `check_residue_gone` and `scan_group`; any other build's asks; landing on main; any slow suite run without the opt-in; another review round, since this one converged.

### Limitations
The build edits `tools/run-gates/run-gates.sh`, so the bar's attribution reads every red OWN and the landing is the owner's (manifest correction 2026-11-08). Units run no gate; a pass verifies with a fixture or a probe of its own code. Role work runs in role agents.
Each suite's held-step log from run 51049694464 is a file under `D:/tmp/claude/s/369377725359/scratchpad/jobs/`, named `held_<suite name, spaces and hyphens as underscores>.txt` (the resolver's is `held_python_resolver.txt`); read the one for your unit before classing its reds. Run no named suite whole, whatever its reason: probe a failing arm with the suite's own setup.

- Every unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders of `memory/LIVE.md`, `memory/backlog/TOOL.md`, the build README and, where a function is added, `memory/map/generated/symbols.json`. A unit that touches those and nothing else its spec does not name owes no deviation record for them.
- Every figure with a unit in an acceptance ledger, such as a count of legs or seconds, carries PINNED with its sha or date on its own line.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`, once for all its files; that record and `memory/project/shell-role.txt` are in every such unit's Files touched. It adds no spawn idiom: read a file with `$(<file)`, never `$(cat file)`. When it adds or removes a function it re-renders `memory/project/code-purpose-pending.txt` with `python tools/playbook/code_enrich.py --write` after its commit, since that render reads HEAD, and commits it alone with a `Pass: none` trailer.
