# Brief — aForeignRunner: the remote bar stops failing for reasons only a developer's machine can satisfy

**Serves:** research TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-1

## The prompt

Another session wrote this opening, `local_639ade3a-0ff5-4cfe-ab31-fcd861fd0428`. It is quoted whole, but for two marks of this run that the record checks ask for: the blob pin on its one line citation, and one bracket.

> Background (from the session that started this one):
> Found while landing two small record-only approvals from another session. The same three legs failed on the main run before the `aParaphrasedWitness` build and on the run after it, so that build did not introduce the failure; it only added its own README to the first red's list. Local push bars are green while CI stays red, so a real regression on main could currently hide behind these. This replaces an earlier proposal that named only `spawn budget` and `brief-recorded`. The causes have not been investigated beyond reading the CI logs.
>
> Task:
> GitHub's `remote-ci` workflow on `main` of coding-governance is red on three legs of the bar. Find each root cause, fix it, and land it as an ordinary gov build (start at `/session-kickoff`; a code build opens as a run through `/unattended`). Cut the branch from `origin/main`.
>
> The three reds, identical in runs 52542346147 and 52604170270 (read them with `gh run view <id> --log-failed`):
>
> 1. `record causes (causes and orphans over the legacy population)`: a build README's `caused-by: <session id>` is refused with "this node holds no session <id>". A CI runner never holds a developer's sessions, so every build README opened since 2026-12-28 fails there (`aFullMint`, `aNamedLanding`, `aParaphrasedWitness`), and each one's records then read as `orphans`. Find the check's code (grep `tools/` for "holds no session"; the text may be assembled from pieces). Check whether another developer node fails the same way. The check should still refuse an id that is malformed or that the node which could know it says is absent, without treating "this machine cannot know" as a failure, and it must say what it did not check.
> 2. `spawn budget (forks per hot entrypoint)`: `check-wiring` measured 48 forks against a ceiling of 46. The traced sites are `tools/check-wiring.sh@5cebe99c:376`, `:1808` and `:2364`. The local bar passes, so explain the difference first. Prefer removing forks to raising the ceiling.
> 3. `brief-recorded`: timed out after 900s [PINNED 2026-12-29], and again on its serial retry. Find what makes it slow on the runner before touching any time limit.
>
> Done means: each cause is stated with evidence, each fix has a test that was seen failing first, the local bar is green, the work is landed, and the `remote-ci` push run for the landed commit is green on these three legs. Do not raise a ceiling or a timeout, or exempt a leg, unless the evidence shows the limit itself is wrong. Slow self-test suites need the owner's typed `slow suites:` line.
>
> Shared notes folder for this group of sessions (outside the repo; read siblings' notes there, leave hand-over notes or large findings there instead of pasting them into messages).

## Placement

request: 153db2f3306f
placed-utc: 2026-12-30T09:38:13Z
disposition: new
build: aForeignRunner
playbook: none
reason: No live build or open ask found owns these reds, and remote-ci run 52630018084 at HEAD 0ac52fdf still fails all three legs. It is new code work under its own draft build: nothing to continue, amend or patch.
evidence: memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-brief.md:14-22; tools/memory-tree/record_causes.py@4c7686dc:441-443; tools/check-wiring.sh@5cebe99c:2448-2453; tools/unattended/lib-unattended.sh@ba02d36f:1994-2053
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
The three legs that keep `remote-ci` red on main grade the tree and not the machine, so the run of the landed commit is green on them.

### Items
1. The causes and orphan checks stop reading "this machine cannot know" as a failure, still refuse a malformed id and one the build's own node says is absent, and name and count what they did not judge [planned TOOL-aForeignRunner-1]
2. `check-wiring --check` forks no more on a machine without the kickoff skill than on one with it, and the fork counter no longer reads the host's home [planned TOOL-aForeignRunner-2]
3. A cold `brief-recorded` run over the whole history finishes inside its declared ceiling on the runner [planned TOOL-aForeignRunner-3]

### Acceptance
- In a fresh clone of main, `record_causes.py --check` exits 0 and names each cause it did not judge; an id the grammar refuses, and one absent on the build's own node, each still red.
- `fork-count.sh --only check-wiring` measures at most 46 with an empty home, where it measures 48 today.
- In a fresh clone, `check-brief-recorded.sh` prints the outcome it printed before, unit for unit, in a fraction of the time.
- The `remote-ci` push run of the landed commit is green on all three legs.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, with `record causes`, `spawn budget`, `brief-recorded` and `pass-order` among its legs.

### Non-goals
- No ceiling raised, no timeout raised, no leg exempted, no waiver row.
- No change to what a run must record, and no edit to any other build's records.
- No change to the workflow file.

### Limitations
- The slow self-test suites run only on the owner's typed opt-in; an arm of one is observed by a direct check.
- The verdict store answers nothing on a runner, whose clone is new each time.

### Reuse
Unit 1 extends `record_causes.py`'s `check_cause_target`, with the runtime kit's `derive_node_tag` for this node and the slug's first letter for the build's. Unit 2 reuses `matchers_of`'s per-run view. Unit 3 extends the subject cache and `_BC_MEMO` of `build_commit` in `lib-unattended.sh`, which `check-pass-order.sh` shares.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
