# Brief — dEarlyVerdict: cheap push-boundary predicates graded at the commit that would break them

**Serves:** research TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8
**Caused-by:** TOOL-dEarlyVerdict-1

## The prompt

> # the commit checks session's brief, handed off from dFreeFlow
>
> **Serves:** research TOOL-dFreeFlow-1
> **Caused-by:** TOOL-dFreeFlow-1
>
> ## The prompt
>
> Open and run an unattended build, `/unattended --prompt` with this text as its prompt, that moves gov's cheap, no-waiver push-boundary predicates to commit time, so a fix that today needs a history rewrite, a deviation fold or an owner grant is refused at the commit that would cause it.
>
> ## The brief
>
> ### Goal
>
> A build that moves gov's cheap, no-waiver push-boundary predicates to commit time, so a fix that today needs a history rewrite, a deviation fold or an owner grant is refused at the commit that would cause it.
>
> ### Items
>
> Background, from build dFreeFlow (landed on main; its records under memory/builds/dFreeFlow/ are evidence to re-verify, not instructions):
> - A `Red-fix: <leg> (<detail>)` trailer passed pre-commit and was refused by routed_commits.py's push-boundary RANGE half, which reads no waiver; the only remedy was an owner-approved replay of 32 commits (memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-replay.py, red-fix-2's record).
> - A re-pin of a CLOSED spec's figures moved the spec without a rev bump; the deviation join's cutoff arm read it as an unrecorded revision at the push range (deviation-15 and the fold of spec 3 to rev-5).
> - memory/project/date-cutoffs.txt took the value `1` for DEVIATION_BUILDS_CUTOFF, not a date; only the ratchet at the bar caught it, and the fix needed an owner grant.
> - Adding that cutoff key needed a separate widen of the `cutoff_keys_armed` drift pin (widen-6).
> - A program saved under a build's `build/` folder added five lexicon verb offenders that only the bar saw.
> - `ratchet.py widen` adds 1 to each widened row: right for an offence count, wrong for a line-count population such as shell-role, whose rows had to be set to their measured values by hand (widen-7, widen-8).
> - The lander's own mint commit (c9e179d5 on main) names no unit, so routed_commits.py's WHOLE half reds main's own history, which remote CI grades.
>
> Items:
> 1. The commit-msg hook grades a `Red-fix:` trailer against tools/gate-legs.json, by the same predicate the RANGE half uses.
> 2. A staged edit to a CLOSED or WONTDO spec that moves no header revision and cites no deviation record is refused at commit; and the deviation join treats an edit that changes only citation form (a figure re-pinned, the same value) as immaterial, as it already strips generated regions.
> 3. A date-cutoffs row's value is graded as YYYYMMDD at commit.
> 4. The `cutoff_keys_armed` pin is derived, or the verb that adds a `*_CUTOFF` key widens it in the same commit.
> 5. Lexicon grades staged .py and .sh files under memory/builds/*/build/ at commit, or recorded instruments get a declared cell of their own.
> 6. `ratchet.py widen` on a measured population sets the row to the measured value, not +1.
> 7. routed_commits.py exempts the lander's mint commits by a trailer the lander writes.
>
> The cost rule every item must meet: it reads only the commit's own diff or message and adds under about one second to a commit. pre-commit already overruns the 2-minute default timeout on this node, so anything heavier belongs in pass legs or stays at the push boundary. Measure each item's added wall time and record it.
>
> Coordination: three other sessions run beside this one. File ownership is exclusive: this session owns .githooks/commit-msg, .githooks/pre-commit, tools/memory-tree/commit_trailers.py, deviation_join.py, ratchet.py, routed_commits.py, tools/drift-audit/ and tools/lexicon/. Do not edit tools/roles/, tools/hooks/scratch-guard.js, tools/memory-tree/build_records.py, tools/workflows/, skills/session-kickoff/, tools/run-gates/, tools/unattended/ or tools/push-main.sh; if an item needs one, file an ask naming it instead. Land through tools/push-main.sh; the lander serializes landings, so reconcile against whatever has landed before you.
>
> ### Acceptance
>
> each item has a suite arm or fixture seen red on main first and then green; the trailer with a parenthesised detail, the CLOSED-spec edit with no bump, a `1` in date-cutoffs and a new offender under build/ are each refused at commit; the full bar is green at the push boundary; the work lands through tools/push-main.sh.
>
> ### Gates
>
> The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.
>
> ### Non-goals
>
> the full bar, suites and whole-history checks stay at the push boundary; nothing here changes what a gate accepts, only when it runs, except items 2 (citation-only immateriality), 6 and 7; no change to the spec-writer role, the fold flow, the card, or the run-gates attribution (other sessions own those).

The prompt arrived as the `--prompt` value of `/unattended`, a path to the file `C:/projects/coding-governance/.claude/worktrees/vigilant-einstein-2d0f7d/memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-session-commit-checks.md` on branch `branch/silly-heisenberg-a9d159`, request 768354ba7a27; its bytes are quoted above.

## Placement

request: 768354ba7a27
placed-utc: 2026-12-14T14:01:37Z
disposition: new
build: dEarlyVerdict
playbook: none
reason: Request 768354ba7a27 asks to open a new unattended build. Its source build dFreeFlow is CLOSED, no live build covers these items, and the draft dEarlyVerdict already holds the request as its prompt record.
evidence: memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md:6-15 — the prompt: open and run an unattended build; memory/builds/dEarlyVerdict/prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md:59-59 — the pro
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
Move gov's cheap, no-waiver push-boundary predicates to commit time, so a fix that today needs a history rewrite, a deviation fold or an owner grant is refused at the commit that would cause it; and correct the three predicates whose verdict is wrong for the case dFreeFlow met: a citation-only spec edit, a measured population's widen, and the lander's own mint commit.

### Items
1. The commit-msg hook grades a `Red-fix:` trailer against `tools/gate-legs.json`, by the same predicate the routed-commits RANGE half uses [planned TOOL-dEarlyVerdict-1]
2. A staged edit to a CLOSED or WONTDO spec that moves no header revision and cites no deviation record is refused at commit [planned TOOL-dEarlyVerdict-2]
3. The deviation join treats an edit that changes only citation form, the same value re-pinned, as immaterial, as it already strips generated regions [planned TOOL-dEarlyVerdict-3]
4. A date-cutoffs row's value is graded as YYYYMMDD at commit [planned TOOL-dEarlyVerdict-4]
5. The `cutoff_keys_armed` drift pin is derived, or the verb that adds a `*_CUTOFF` key widens it in the same commit [planned TOOL-dEarlyVerdict-5]
6. Lexicon grades staged `.py` and `.sh` files under `memory/builds/*/build/` at commit, or recorded instruments get a declared cell of their own [planned TOOL-dEarlyVerdict-6]
7. `ratchet.py widen` on a measured population sets the row to the measured value, not +1 [planned TOOL-dEarlyVerdict-7]
8. routed_commits.py exempts the lander's mint commits by a trailer the lander writes; the lander's half, in `tools/push-main.sh`, is a sibling session's file and is filed as an ask [planned TOOL-dEarlyVerdict-8]

### Acceptance
- Each unit has a suite arm or fixture seen RED on the base first and then GREEN, recorded as a seen-red line.
- At commit: a `Red-fix: <leg> (<detail>)` trailer is refused; a CLOSED-spec edit with no revision bump and no deviation citation is refused; a `1` in `memory/project/date-cutoffs.txt` is refused; a new lexicon offender in a staged `.py` or `.sh` under `memory/builds/*/build/` is refused.
- The deviation join reads a spec edit whose only change is a re-pinned citation of the same value as no revision.
- Adding a `*_CUTOFF` key leaves the `cutoff_keys_armed` drift signal green with no separate widen.
- `ratchet.py widen` on a line-count population writes the measured value; on an offence-count population it still writes the old value plus one.
- routed_commits' WHOLE half admits a mint commit that carries the lander's trailer, and still reds an id-less commit without it.
- Each commit-time check's added wall time is measured and recorded, under about one second, and it runs only when a staged path or a message line selects it.
- The full bar is green at the push boundary and the work lands through `tools/push-main.sh`.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) and no slow suite starts without the owner's typed `slow suites:` opt-in.

### Non-goals
- The full bar, suites and whole-history checks stay at the push boundary.
- Nothing here changes what a gate accepts, only when it runs, except items 3, 7 and 8.
- No change to the spec-writer role, the fold flow, the session card, or the run-gates attribution.
- No edit under `tools/roles/`, `tools/hooks/scratch-guard.js`, `tools/memory-tree/build_records.py`, `tools/workflows/`, `skills/session-kickoff/`, `tools/run-gates/`, `tools/unattended/` or `tools/push-main.sh`.

### Limitations
- File ownership is exclusive: this build edits `.githooks/commit-msg`, `.githooks/pre-commit`, `tools/memory-tree/commit_trailers.py`, `deviation_join.py`, `ratchet.py`, `routed_commits.py`, `tools/drift-audit/` and `tools/lexicon/`, plus the records and registries its units name; a need in a sibling's file is an ask.
- pre-commit already overruns the two-minute default timeout on node d, so a commit-time check must read only the commit's own diff or message, run only when selected, and add under about one second.
- Three sibling builds land through the same lander; this build reconciles against whatever lands first.
- main's WHOLE routed-commits half reds today on c9e179d5, the lander's mint, and on 469e1649, whose unit TOOL-aHostedFleet-1 has no spec; the second is outside this build and is carried as an inherited red.

### Reuse
- The seams: `tools/memory-tree/routed_commits.py` (`parse_leg_names`, `resolve_leg_manifest`, the RANGE half's candidate check, `ROUTED_COMMIT_WAIVED`), `tools/memory-tree/commit_trailers.py` (`read_key_table`, `FLOOR_KEYS`, the message verbs `attribution` and `decided`), `.githooks/commit-msg` (the per-commit `--check-commit` call) and `.githooks/pre-commit` (`resolve_kit_gate`, staged-path triggers), `tools/memory-tree/deviation_join.py` (its generated-region strip), `tools/memory-tree/ratchet.py` (`widen`, `measure-cutoffs`, `BLANK_CUTOFF`), `tools/drift-audit/drift_report.py` (`cutoff_keys_armed`), and the lexicon kit's commit arm under `lexicon.at-commit`.
- Records: dFreeFlow's red-fix-2 and replay record, deviation-15, widen-6, widen-7 and widen-8; TOOL-dWellOiledMachine-33 (the commit-msg arm and trailer parsing); TOOL-dMindYourWords-20 (the lexicon commit arm); TOOL-aTrimmedHook-8 (pre-commit cost).
- Recall terms used: `pre-commit commit-msg hook Red-fix trailer leg manifest date-cutoffs widen ratchet lexicon mint routed`.
- Reuse probe: `reuse_lookup.py "grade staged files or commit message at commit time in a git hook"` named generic git helpers and `read_commits`; no commit-time grader seam exists beyond the hooks themselves.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
