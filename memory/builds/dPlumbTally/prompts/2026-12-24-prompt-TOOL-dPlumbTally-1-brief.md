# Brief — dPlumbTally: the pass scan counts what the bar counts, and an attribution sees a moved file's old path

**Serves:** research TOOL-dPlumbTally-1 TOOL-dPlumbTally-2
**Caused-by:** TOOL-dPlumbTally-1

## The prompt

> In the coding-governance repo, run `/session-kickoff`, then carry one build with two units on `tools/run-gates/`.
>
> 1. `tools/run-gates/pass_shell.py` scans only the shell files a pass touched, so `--spawn-idioms` loads no library those files source and undercounts sites that depend on one. Observed: for `pure-fn-subst` it measures 41 in `tools/unattended/unattended.sh` and 7 in `tools/run-gates/run-gates.sh`, while the full scan (`python tools/gate-lint/sh_hygiene.py --spawn-idioms memory/project/spawn-idiom-sites.txt . ':!*.test.sh' ':!memory/'`) accepts 42 and 8. Its finding tells the reader to lower a registry row that is right. Make the pass scan count what the full scan counts, or say it cannot judge that row.
> 2. `tools/run-gates/run-gates.sh`, near line 5781, reads the attribution's changed paths with `git diff --name-only "$ATTR_RSHA"`. With rename detection on, a moved file shows only its new path, so a red on the old path can be attributed wrongly. The read near line 3441 already passes `--no-renames`. First show the failing case, then fix it.
>
> Specs go through gov-spec-writer and code through gov-builder. Each fix needs a test seen failing first. Slow held suites run only on the owner's typed `slow suites:` line; run the affected arm alone and report the suite as owed.
>
> Done means: the pass scan and the full scan agree on the two files above, a moved file's old path is among the changed paths, and the full bar is green. Merging to main and pushing each wait for the owner's explicit ask.

The prompt arrived from the coordinating session as this session's task.

## The brief

### Goal
A spawn-idiom finding printed at a pass carries the figure the bar's own run of that row measures, and the red attribution's changed paths name both sides of a rename, so neither reader sends its reader to the wrong act.

### Items
1. `run_scan` in `tools/run-gates/pass_shell.py` appends the touched paths to the spawn-idiom row's argv, so `scan_spawn_tree` in `tools/gate-lint/sh_hygiene.py` never loads a sourced library outside them. The pass scan must measure a touched file as the bar's own run of the row does.
2. The attribution's changed-path read in `tools/run-gates/run-gates.sh` names both sides of a rename, as the runner's two other whole-tree diffs and the `GRADER_PROBE` of `verdict_flow.py` do.

### Acceptance
- A1 Over `--base e0f261ed` at `1142b3cb`, `pass_shell.py` prints no finding on `tools/run-gates/run-gates.sh`, `tools/unattended/unattended.sh` or `tools/unattended/check-unattended.sh`, whose rows the bar's run accepts; today it prints one on each and exits 1.
- A2 A fixture file whose one `$(f …)` site calls a function of a library the pass did not touch, at its right row, prints no finding, and one site past the row prints a growth finding with the bar's figure; the first half is red on today's module.
- A3 A fixture bar whose working tree moves a helper out of a red leg's directory reads that leg OWN, its comparator the old path; today's runner reads it otherwise.
- A4 The full bar is green at the build's tip.

### Gates
The merge bar, `bash tools/run-gates/run-gates.sh`, once after the last unit. The run-gates canary is a held slow suite: it runs only on the owner's typed `slow suites:` line, and is reported owed.

### Non-goals
- The spawn scanner's own classes, population or library resolution in `tools/gate-lint/sh_hygiene.py`.
- The shell-role scan, which counts one file at a time and needs no other.
- `core.quotePath` and `-z` in the attribution's reads: `derive_comparator` compares git's own spelling on both sides.
- Any registry count, any other rename-aware read in the tree, and dSteadyBar's asks.

### Limitations
- The build edits `tools/run-gates/run-gates.sh`, so the bar's attribution reads every red OWN and the landing is the owner's (manifest correction 2026-11-08).
- A pass runs no merge bar and no suite. An arm is verified by a probe built from its suite's own setup, never by running `run-gates.test.sh` whole.
- A shell file's growth widens its `shell-role` row in the same commit through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`; no spawn idiom is added.
- Every unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders, and a figure with a unit in a ledger carries PINNED with its sha or date.

### Reuse
- Seams: `run_scan`'s `tries` list, which already runs the spawn row once over the bar's own population and filters its findings to the touched paths; the attribution's `ATTR_CHG` read and the read of `base.moved` beside it; the arms 14h2 and section 7 of `tools/run-gates/run-gates.test.sh`, whose fixtures `$PLR` and `build_attr_fixture` the new arms extend.
- Records: TOOL-dEarlyRed-1 and TOOL-dEarlyRed-13 (the pass scan and its remedies), TOOL-dQuietDisk-5 (the runner's `--no-renames` read), TOOL-dMendedMail-16 (`derive_comparator`'s home), `memory/gotchas/porcelain-diff-names-a-rename-by-its-destination.md`.
- Recall terms used: `pass_shell spawn-idioms registry pathspec library sourced pure-fn-subst attribution comparator rename no-renames KF3 changed paths`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt, which ordered both the kickoff and the build
