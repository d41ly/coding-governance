# Brief — dTimedGlance: the runner's other process-table reads

**Serves:** research TOOL-dTimedGlance-1
**Caused-by:** TOOL-dLinkedLibrary-133

## The prompt

> Bound the remaining unbounded `ps` reads in `tools/run-gates/run-gates.sh`: `remove_descendants` (`ps -ef` into a snapshot), `scan_group` (`ps -e -o pid,pgid`, then `ps -e`) and `check_residue_gone` (`ps -ef` into a snapshot). A `ps` that never returns hangs each of them, and so the bar.
>
> Open the work with `/session-kickoff`, file the ask, and follow the repository's charter: a spec from `gov-spec-writer`, then a build by `gov-builder`. Reuse the way `measure_foreign` bounds its read, extracting one shared helper instead of copying it three times. Decide per function what a timed-out read means: these functions kill processes or judge leftovers, so an unanswered read must never be taken for "nothing is running".
>
> Done means: with a stub `ps` that hangs, each function returns within its bound and reports the read as unknown; each new test was seen failing on the old code; the merge bar is green apart from reds that main already has. Do not run the slow held suites without the owner's typed `slow suites:`. Do not merge or push without the owner's explicit ask.

— the task the session `local_7320cad1-9f9f-4e24-a131-e99b2f96ac9e` handed to this one, 2026-12-24

## The brief

### Goal
Give the merge-bar runner one bounded process-table read that every `ps` in `tools/run-gates/run-gates.sh` goes through, so a `ps` that never answers can hold neither the reap, the retry verdict nor the start of a bar, and make each caller report an unanswered read as unknown instead of as an empty table. One unit, TOOL-dTimedGlance-1, order 1, Tier-2, base 3ee136935d.

### Items
1. One helper holds the bound the way `measure_foreign` does it since TOOL-dSteadyBar-10 and TOOL-dSteadyBar-12: the shell that starts `ps` holds the bound and does the kill, the `ps` writes to a file and never to a pipe, no `timeout` is needed, and the caller's own read is a little longer. It takes the `ps` arguments, and it tells an answered read from one that breached or failed.
2. `measure_foreign` calls the helper too, so the runner holds one copy. Its census line, its `unknown`, its bound and the truncation of its file do not change.
3. `remove_descendants`: an unanswered read still kills the root pid it was given, and says on stderr that the descendants of that pid are unknown. It never stays silent, since silence there means the tree is gone. A snapshot file that cannot be made is an unread table too; today it returns with nothing killed and nothing said.
4. `scan_group`: an unanswered read is its own non-zero answer, apart from the existing rc 2 for a table with no group column. After a breach the second `ps` form is not tried, since it would hang as well. `remove_group_residue` stops on it and says so where a reader can see it: the worker sends its stdout to /dev/null today.
5. `check_residue_gone`: an unanswered read, from its own snapshot or from `scan_group`, leaves RESIDUE non-empty with words that say the process table did not answer, so the attempt never reads as cleared and HOST is never read beside it.
6. The start-up `ps -W` lookup of the runner's winpid is bounded as well, and its fallback line says that `ps` did not answer rather than that no winpid resolves.
7. The worst case is added up: how long one leg, the wall and the EXIT trap can spend when every read breaches, against `GATE_REAP_BOUND` and the declared ceilings. A breach must not repeat once per leg without a limit.
8. New arms, each driven by a `ps` stub that never answers, one per caller, on functions sliced out of the runner. Each asserts the return within the bound, the words that say unknown, and that the breached `ps` is gone. Each arm has a control over the real `ps`, so an implementation that always answers unknown reds.
9. Every existing slice of these functions, in `tools/run-gates/run-gates.test.sh`, `tools/run-gates/run-gates.evidence.test.sh` and `tools/run-gates/measure_legs.py`, also takes the helper, or it calls a function that is not there.
10. Every figure with a unit carries PINNED or DERIVED on its own line, red-when clauses included.

### Acceptance
With a stub `ps` that never answers, each of `remove_descendants`, `scan_group`, `check_residue_gone` and the start-up lookup returns within its bound and reports the read as unknown, and no breached `ps` is left. The same probes over the runner at 3ee136935d red. With the real `ps`, each function answers as it does today: the tree is killed, the group's members are listed and a clean attempt reads clean. `measure_foreign` still passes the probes of TOOL-dSteadyBar-10 and TOOL-dSteadyBar-12.

### Gates
The merge bar, at the owner's landing; the legs run-gates canary, run-gates evidence and measure-legs selftest. Held suites run only on the owner's typed `slow suites:` opt-in.

### Non-goals
Process-table reads outside `tools/run-gates/run-gates.sh`, those of `tools/process-monitor/` and of `profile_bar.py` among them; the turnstile; a change to what the reap kills when `ps` answers; the census's meaning, period or line; landing on main; any slow suite run without the opt-in.

### Limitations
The build edits `tools/run-gates/run-gates.sh`, so the bar's attribution reads every red OWN and the landing is the owner's (manifest correction 2026-11-08). It is built on the unlanded branch of dSteadyBar and touches none of that build's records. Units run no gate; a pass verifies with a fixture or a probe of its own code. Role work runs in role agents. Run no named suite whole: probe an arm with the suite's own setup.

- The unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders of `memory/LIVE.md`, `memory/backlog/TOOL.md`, the build README and, where a function is added, `memory/map/generated/symbols.json`. A unit that touches those and nothing else its spec does not name owes no deviation record for them.
- Every figure with a unit in an acceptance ledger, such as a count of legs or seconds, carries PINNED with its sha or date on its own line.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`, once for all its files; that record and `memory/project/shell-role.txt` are in the unit's Files touched. It adds no spawn idiom: read a file with `$(<file)`, never `$(cat file)`. When it adds or removes a function it re-renders `memory/project/code-purpose-pending.txt` with `python tools/playbook/code_enrich.py --write` after its commit, since that render reads HEAD, and commits it alone with a `Pass: none` trailer.
- A change to a shipped kit file moves that kit's version, as the kit's own descriptor says.

### Reuse
`measure_foreign` in `tools/run-gates/run-gates.sh` is the seam: its bounded read is lifted out into the helper. The arms extend the `ps-sleep` stub, `check_ps_gone` and the V3 slice of `tools/run-gates/run-gates.evidence.test.sh`. Prior records: TOOL-dSteadyBar-10, TOOL-dSteadyBar-12, TOOL-aNamedWedge-2, TOOL-dDerivedDocket-26, TOOL-aQuenchedHarness-7.

## Drawn from the session

> A possible fourth read: `_pm_win=$(ps -W … | awk …)`, at line 3358 on main and 3363 on the branch, also shows no bound on that line. The spec should cover it or rule it out.
— agent, 2026-12-24

> Start on its branch
— owner, 2026-12-24

## Owner confirmation

Asked: Start now on dSteadyBar's unlanded branch instead of waiting?
Answer: Start on its branch
