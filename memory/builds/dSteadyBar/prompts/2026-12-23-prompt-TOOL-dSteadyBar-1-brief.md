# Brief — dSteadyBar: the bar's own HIGH asks

**Serves:** research TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11
**Caused-by:** TOOL-dSteadyBar-1

## The prompt

> Open and carry one gov build for these HIGH asks on `tools/run-gates/`, `tools/push-main.sh` and the pre-push hook.
>
> A. Held suites, red on daily held run 51049694464 at `dcfa9270`:
> - run-gates canary: TOOL-aLevelledCopy-18
> - run-gates gov canary: TOOL-aLevelledCopy-17
> - run-gates evidence: TOOL-dQuietDisk-52
> - measure-legs selftest: TOOL-dTrueNorth-101
> - pre-push self-test: TOOL-aBriskPreflight-14, TOOL-aPairedSlots-17, TOOL-aPrimedIndex-12
> - push-main self-test: TOOL-aBriskPreflight-13, TOOL-aPairedSlots-16, TOOL-aPrimedIndex-11
> - pre-push run-log line: TOOL-dTrackedAtlas-13
> - python resolver (behaviour + inline parity + idiom ban): TOOL-aLevelledCopy-15
> - line-length gate selftest: TOOL-dCalibratedLens-49
>
> B. TOOL-dLinkedLibrary-131: `measure_foreign` in `tools/run-gates/run-gates.sh` bounds `ps -ef` only when `CEILINGS_LIVE=1`. Re-observed 2026-12-23: the else branch is a bare `ps -ef > "$snap"`, so a hung ps still holds the bar.
>
> C. TOOL-dUnstuckLanding-26: no gate yet checks that a merge in the pushed range keeps every line its second parent added over the merge-base, or names it superseded. Merge `01c22e15` once reverted TOOL-dMendedRecall-2 and -3 unseen. A grep on 2026-12-23 found no such gate.
>
> Steps:
> 1. Run `/session-kickoff` first: mint your node-d slug and open the build, its roster claiming these ids.
> 2. Specs go through `gov-spec-writer`, units through `gov-builder`.
> 3. Triage A from `gh run view 51049694464 --log-failed`: class each suite own-code vs runner-environment before fixing.
>
> Read the manifest correction of 2026-11-08 first: a build that edits `tools/run-gates/run-gates.sh` reads every red OWN, so it hands its landing to the owner. Run its red legs on an `origin/main` worktree early.
>
> The held suites are slow. Run them only on the owner's typed `slow suites:` opt-in in this session; without it, warn that the run is owed.
>
> Done means: the suites green or classed environment, B and C met by their accept lines, and every listed ask closed.

## The brief

### Goal
Make the nine held suites that grade the bar, the lander and the pre-push hook green on the daily held job at the default branch's tip, or name the runner trait that reds them; bound the census's `ps -ef` read in every mode; and add a leg that reds a merge in the pushed range which drops lines its second parent added over the merge-base.

### Items
1. run-gates canary green (TOOL-aLevelledCopy-18).
2. run-gates gov canary green (TOOL-aLevelledCopy-17).
3. run-gates evidence green (TOOL-dQuietDisk-52).
4. measure-legs selftest green or its timing arms classed environment (TOOL-dTrueNorth-101).
5. pre-push self-test green (TOOL-aBriskPreflight-14, TOOL-aPairedSlots-17, TOOL-aPrimedIndex-12).
6. push-main self-test green (TOOL-aBriskPreflight-13, TOOL-aPairedSlots-16, TOOL-aPrimedIndex-11).
7. pre-push run-log line green (TOOL-dTrackedAtlas-13).
8. python resolver suite green (TOOL-aLevelledCopy-15).
9. line-length gate selftest green (TOOL-dCalibratedLens-49).
10. `measure_foreign` bounds `ps -ef` whatever `CEILINGS_LIVE` reads (TOOL-dLinkedLibrary-131).
11. The merge-loss check armed on the ask's three accept cases (TOOL-dUnstuckLanding-26); the prompt's grep missed the shipped `lexicon.py --merge-losses`, so no new leg is built.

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

### Reuse
The suites' own fixtures; `measure_foreign`'s existing bounded spelling (`timeout -k 1s 10 ps -ef`, TOOL-aNamedWedge-2); the per-parent added-set readers of TOOL-dMindYourWords-36 and -43; the reuse scout's record names each seam.

## Drawn from the session

> Go, no spec audit
— owner, kickoff answer, 2026-12-23

## Owner confirmation

Asked: dSteadyBar is ready: 11 Tier-2 units, one per held suite (9) plus the census bound (TOOL-dLinkedLibrary-131) and the merge-keeps-both-sides leg (TOOL-dUnstuckLanding-26). The log reads nearly every red as own code. Go, and should the build declare `spec-audit:`? I recommend yes, since it has more than two units. The landing stays yours because the build edits run-gates.sh. No slow suite runs without your typed `slow suites:`.
Answer: Go, no spec audit
