# Brief — aPunctualBrief: the brief a unit was built from is on record before the unit is built

**Serves:** research TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3
**Caused-by:** TOOL-aPunctualBrief-1

## The prompt

> Background (from the session that started this one):
> Repository gov (coding-governance) ships governance kits for running coding agents and uses every kit on itself. Work happens as builds under `memory/builds/<slug>/`, each made of units; an unattended run carries a build to landing with no owner turn and keeps its state in that folder's `RUN.md`. For each unit the run hands a builder agent a written brief and records that hand-off as a `brief` row in `RUN.md`. Build `aStraightErrand` was finished on 2026-12-26 but could not land, because one unit's brief row was committed one commit late; the owner had to approve an exception on 2027-01-01, and then asked for this build so that it stops happening. The owner prefers plain, short reports with clickable links, and expects builds to be run as unattended runs that land themselves. You are on node `a` (Windows, Git Bash and PowerShell).
>
> Task:
> /unattended --prompt
>
> The owner's request, verbatim: "In a fully oriented handoff session, start a build to design and implement a fix to the brief required to be listen in the run record - why does it happen (run records exist for a reason), why can't all units be listed in the record at the right time, how to avoid units from blocking the builds/landings, and a fix that falls into the current architecture."
>
> ("listen" means "listed".) Open this as an unattended run with a new build slug of your choice, `authorized-by: prompt`, carried through to landing.
>
> ## Before you start
> - Your worktree is probably cut from local `main`, which is behind `origin/main`. Run `git fetch origin main` and `git merge --ff-only origin/main` first, so the run's BASE is the current `origin/main`.
> - Use `python3` for the repo tools.
>
> ## The problem
> The merge-bar leg `brief-recorded` (`tools/unattended/check-brief-recorded.sh`) goes red when a CLOSED unit's build commit carries no usable `brief · item <unit-id>` row in the run record, `memory/builds/<slug>/RUN.md`. It reads that file AT the build commit, and a built commit is never rewritten (principle P19). So a row that is missing or late can never be repaired, the red only surfaces at the close's full bar, and the sole way out is an exception row in `memory/project/brief-recorded-waiver.txt`. In an unattended run that exception is withheld for safety, so the landing stops and waits for the owner.
>
> ## What is already measured (checked on 2027-01-01; re-check what you rely on)
> On `origin/main` the exception list holds 49 seeded rows plus over 80 added by `widen` since 2026-11-22, across a dozen or so builds. So this is a recurring class, not one unit's slip. The `widen` records (`memory/builds/*/build/*-widen-*.md`) give their reasons. The ones I read show three different causes:
> 1. **The verb was never called.** The driver rendered and spawned the builder's handoff but skipped `unattended.sh --brief`. Cases: `TOOL-aNamedLanding-3`, `TOOL-dWellOiledMachine-1019`, and the five `TOOL-dEarlyRed` units 8, 9, 10, 12 and 13.
> 2. **The row was written but missed the build commit.** `--brief` only STAGES its row and relies on the builder's commit to carry it. A commit made with a pathspec leaves it behind, and it rides the next records commit. Cases: `TOOL-dOwnedPocket-1` and `-2`, and `TOOL-aStraightErrand-8`. For the last one, the row is stamped 2026-12-26T06:21:05Z, the build commit `e1fbf83a83` was made at 06:29:07Z without touching `RUN.md`, and the row landed in `814cf63b21`. The run's other unit commits did carry `RUN.md`. How that one commit left it out is NOT established; find out.
> 3. **The leg picked the wrong build commit.** For `TOOL-dEarlyVerdict-1` it took an earlier spec commit as the build commit, while the real one carries the row.
> I did not read the reasons for the large batches (`dLinkedLibrary`, `dWellOiledMachine`, `dReboundCard`, `dBoundRoles`, `aTetheredBrood`, `dQuietDisk`). Classify all of them before you design.
>
> ## Questions the build must answer, in its records and its wrap-up
> - Why does it happen? Give a count per cause over the whole population.
> - What does the row prove that the committed prompt file, the rendered handoff's marker and the `dispatch` row do not already prove? Run records exist for a reason: keep what the row is for.
> - Why can't every unit be listed at the right time, and which step should own writing the row?
> - How does a missing or late row stop blocking a build or a landing, without making the check meaningless?
>
> ## Directions to weigh (hypotheses, not decisions; find better ones if they exist)
> - Make the row a by-product of the act it records (rendering or dispatching the builder's handoff), so no separate verb can be forgotten.
> - Refuse at the build commit, or earlier at the spawn, while the fix still costs seconds.
> - Let the row be committed by the step that writes it, before the build commit, instead of staged for someone else's commit.
> - Let the leg accept committed evidence that existed before the build commit, where it proves the same fact.
> - Fix how the leg picks the build commit.
> Test the candidates against the real history: replay each over the existing exceptions AND over units that pass today, and show each new check both failing and passing.
>
> ## Limits
> - The fix must fit the current architecture, including the dClosedLoop rebuild, which is not finished: read its records first. The principles that bear most are P2 (witnessed hand-offs), P19 (built work is never rewritten), P22 (position is derived), P26 (typed records) and P35 (every record names its cause), and the practices `derive`, `gate`, `left-shift` and `reuse`.
> - Do not simply delete the check, widen the exception list, or exempt whole classes of unit. If the list can shrink once the fix lands, shrink it through `tools/memory-tree/ratchet.py`.
> - Every kit ships to adopters, so a change needs its upgrade step, docs page under `help/` and version handling.
> - Slow self-test suites are NOT authorised. They need the owner's own typed `slow suites:` line; name the ones owed in the wrap-up.
> - Never use bare `git stash`, and never bypass hooks.
>
> ## Where to look
> - `tools/unattended/check-brief-recorded.sh`: its long header records why it reads the build commit and not the parent, and the 2026-09-13 owner ruling on units built outside a run.
> - `tools/unattended/unattended.sh` (`--brief`, `--dispatch`, `--check-commit`, `--close`), `tools/roles/handoff.py`, `tools/roles/spawn-guard.js`, `tools/workflows/unattended-unit.js`, and `.githooks/`.
> - `memory/guides/UNATTENDED-PROTOCOL.md` and `memory/guides/UNATTENDED-VERBS.md`.
> - Prior builds: `aHoistedPass` (made the leg), `dBriefedPass` (made the verb), `dPolishedVitrine` (the owner's ruling), `dPardonedBriefs` (earlier exceptions). Use `/memory-recall` for the rest.
>
> ## Overlap with a landing in progress
> Build `aStraightErrand` (branch `branch/exciting-shtern-a1edfc`) is being landed by the session that wrote this brief. It adds `tools/roles/close_pass.py`, the one command that makes a builder's commit, and changes `tools/workflows/unattended-unit.js`, `tools/roles/` and `tools/memory-tree/`. It is not on `origin/main` yet. Do not edit that branch or merge it yourself. Before you build, fetch again: if it has landed, take `origin/main` in, because `close_pass.py` may be the natural place for part of this fix. If it has not, design so that the fix also holds for a commit made through it, and take `origin/main` in again before landing.
>
> ## Done means
> The causes are counted and recorded, the fix is built, reviewed and landed on `origin/main` with the full bar green, a unit can no longer reach the close with a missing or late brief row that nothing warned about, and the wrap-up answers the four questions in plain language.
>
> Shared notes folder for this group of sessions (outside the repo; read siblings' notes there, leave hand-over notes or large findings there instead of pasting them into messages): C:\Users\daily-agent\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\side-session-notes\local_a03057fa-6f9b-4fd5-bf92-3138cd100783

Another session wrote this opening, `local_a03057fa-6f9b-4fd5-bf92-3138cd100783`, which quotes the owner in it. It reached
this session as its first message on 2027-01-01 and was recorded with `--request` as fdbf086f38de.

## Placement

request: fdbf086f38de
placed-utc: 2027-01-01T11:45:46Z
disposition: new
build: aPunctualBrief
playbook: none
reason: No live build owns this: TOOL-dLinkedLibrary-127 and TOOL-aRepatriatedFork-48 name parts of the class as open asks of builds no longer live. The request orders a build of its own that ships code: a feature, no patch.
evidence: memory/builds/aPunctualBrief/prompts/2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md:14-14; TOOL-dLinkedLibrary-127; TOOL-aRepatriatedFork-48; tools/unattended/unattended.sh@8254fbca:20610-20663; tools/loop/scenarios.toml@b1d4f7a4:11-17
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
Find out why a unit's brief row goes missing from the run record or arrives a commit late, and make that impossible to do
unwarned, so a landing no longer stops on a record nobody can repair.

### Items
1. Count why it happens, per cause, over every exception on record [planned TOOL-aPunctualBrief-1]
2. Say what the row proves that no other record proves, and keep that [planned TOOL-aPunctualBrief-1]
3. Say why not every unit can be listed at the right time today, and name the step that owns the row [planned TOOL-aPunctualBrief-2]
4. Stop a missing or late row from blocking a build or a landing, with the check still able to fail [planned TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-3]
5. Fit the fix into the current architecture, dClosedLoop's included, and ship its upgrade step and its help page [planned TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3]
6. Shrink the exception list by every row the fix makes unnecessary [planned TOOL-aPunctualBrief-3]

### Acceptance
- A1 One record gives the count per cause over every row of `memory/project/brief-recorded-waiver.txt`, with the command that counted it.
- A2 Each candidate is replayed over the exceptions and over the units that pass, its refusals counted on both sides, and the losing ones are recorded with the figure that lost.
- A3 A pass commit with no usable brief row in its own tree is refused when it is made, and one with the row is admitted.
- A4 A builder's work order is refused while the row is not committed, and rendered once it is.
- A5 The leg accepts a row written in time and committed late, still fails on one never written, and is green on the whole history with a shorter exception list.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, green at the push boundary through `bash tools/push-main.sh`. The held
self-test suites need the owner's typed `slow suites:` line, which this prompt does not carry, so any owed is named and not run.

### Non-goals
- Deleting the check, adding exceptions, or exempting a class of unit.
- Rewriting a built commit, or backdating a row.
- Changing which commit the `pass-order` leg reads as a unit's build commit.
- Editing or merging the branch of `aStraightErrand`, which another session is landing.

### Limitations
- Built work is never rewritten (P19), so whatever the commit misses can only be refused before it is made or judged on what history holds.
- The unattended and the roles kits ship to adopters, and an adopter may wire no `commit-msg` hook.
- `aStraightErrand` adds `close_pass.py`, which commits the whole index; the fix must hold for a commit made through it.

### Reuse
- The seams: `verb_brief` and `check_commit_message` in `tools/unattended/unattended.sh`, the leg `tools/unattended/check-brief-recorded.sh`, the one trailer reader `tools/unattended/commit_trailers.py`, `render_handoff` and `facts` in `tools/roles/handoff.py`, and `tools/memory-tree/ratchet.py` for the list.
- Records: `TOOL-aHoistedPass-7`, `TOOL-dBriefedPass-2`, `TOOL-dPolishedVitrine-14`, `TOOL-dPardonedBriefs-1`, `TOOL-dLinkedLibrary-127`, `TOOL-aRepatriatedFork-48`, `TOOL-aRepatriatedFork-51`, `TOOL-aWindowedPass-3`, `TOOL-aLighterUnit-3`.
- Recall terms used: `brief row, brief-recorded, build commit, stage_or_fail, dispatch row, waiver, records commit, run-state file, pass commit, P19, spawn guard, handoff marker`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
