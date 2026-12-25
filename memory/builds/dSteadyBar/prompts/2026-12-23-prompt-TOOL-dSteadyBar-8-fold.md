**Serves:** research TOOL-dSteadyBar-8
**Caused-by:** TOOL-dSteadyBar-8

# Brief: TOOL-dSteadyBar-8's 4 deviation record(s), folded into its spec

## The prompt

> Go, no spec audit

— the owner, 2026-12-23, starting the attended build whose brief is `memory/builds/dSteadyBar/prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md`.

## The brief

### Goal
FOLD: fold the deviation record(s) of TOOL-dSteadyBar-8 into its spec as one rev bump with a revision-log line naming each: `memory/builds/dSteadyBar/build/2026-12-23-build-TOOL-dSteadyBar-8-deviation-12.md`, `memory/builds/dSteadyBar/build/2026-12-23-build-TOOL-dSteadyBar-8-deviation-13.md`, `memory/builds/dSteadyBar/build/2026-12-23-build-TOOL-dSteadyBar-8-deviation-14.md`, `memory/builds/dSteadyBar/build/2026-12-23-build-TOOL-dSteadyBar-8-deviation-15.md`.

### Items

1. Fold each record into the section it departs from, as its Risk and Follow-through say.
2. Take one rev bump to rev-2, dated 2026-12-23, keeping the status word CLOSED, with a revision-log line citing this fold record and each deviation record.
3. Clear this spec's one red in the citation leg: the line citation of `tools/push-main.sh` in section 4 becomes a symbol citation, or a blob-pinned line from `python tools/playbook/positional.py pin <this spec>`. Every figure with a unit carries PINNED or DERIVED on its own line.

### Acceptance
Items 1 to 9: each failing arm passes in a hermetic probe built from its suite's own setup, and the suite reads green on the daily held job at the tip once the owner lands it; an arm whose red is the runner's is classed ENVIRONMENT with the trait named. Item 10: the census bounds its ps read and records `unknown` on a breach, and a fixture proves a hung ps cannot hold the runner. Item 11: a fixture repository whose merge resolves a conflict to one side, dropping the other side's added function, reds the leg naming the merge and the file; the same merge resolved with both sides kept is green; a line the second parent added and a later commit deliberately removed is not reported.

### Gates
The merge bar, at the owner's landing; the nine suites' legs, the census's leg and the new merge leg. Held suites run only on the owner's typed `slow suites:` opt-in.

### Non-goals
Every other held suite red in run 51049694464; remote CI's workflow file; the asks the 2026-12-23 status review gave to the five sibling builds; landing on main; any slow suite run without the opt-in.

### Limitations
The build edits `tools/run-gates/run-gates.sh`, so the bar's attribution reads every red OWN and the landing is the owner's (manifest correction 2026-11-08). Units run no gate; a pass verifies with a fixture or a probe of its own code. Role work runs in role agents.
Each suite's held-step log from run 51049694464 is a file under `D:/tmp/claude/s/369377725359/scratchpad/jobs/`, named `held_<suite name, spaces and hyphens as underscores>.txt` (the resolver's is `held_python_resolver.txt`); read the one for your unit before classing its reds. Run no named suite whole, whatever its reason: probe a failing arm with the suite's own setup.

- Every unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders of `memory/LIVE.md`, `memory/backlog/TOOL.md`, the build README and, where a function is added, `memory/map/generated/symbols.json`. A unit that touches those and nothing else its spec does not name owes no deviation record for them.
- Every figure with a unit in an acceptance ledger, such as a count of legs or seconds, carries PINNED with its sha or date on its own line.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`, once for all its files; that record and `memory/project/shell-role.txt` are in every such unit's Files touched. It adds no spawn idiom: read a file with `$(<file)`, never `$(cat file)`. When it adds or removes a function it re-renders `memory/project/code-purpose-pending.txt` with `python tools/playbook/code_enrich.py --write` after its commit, since that render reads HEAD, and commits it alone with a `Pass: none` trailer.
