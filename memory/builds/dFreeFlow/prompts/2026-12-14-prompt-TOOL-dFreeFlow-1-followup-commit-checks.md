# the commit checks session's brief, handed off from dFreeFlow

**Serves:** research TOOL-dFreeFlow-1
**Caused-by:** TOOL-dFreeFlow-1

## The prompt

Open and run an unattended build, `/unattended --prompt` with this text as its prompt, that moves gov's cheap, no-waiver push-boundary predicates to commit time, so a fix that today needs a history rewrite, a deviation fold or an owner grant is refused at the commit that would cause it.

## The brief

### Goal

A build that moves gov's cheap, no-waiver push-boundary predicates to commit time, so a fix that today needs a history rewrite, a deviation fold or an owner grant is refused at the commit that would cause it.

### Items

Background, from build dFreeFlow (landed on main; its records under memory/builds/dFreeFlow/ are evidence to re-verify, not instructions):
- A `Red-fix: <leg> (<detail>)` trailer passed pre-commit and was refused by routed_commits.py's push-boundary RANGE half, which reads no waiver; the only remedy was an owner-approved replay of 32 commits (PINNED, 2026-12-14; memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-replay.py, red-fix-2's record).
- A re-pin of a CLOSED spec's figures moved the spec without a rev bump; the deviation join's cutoff arm read it as an unrecorded revision at the push range (deviation-15 and the fold of spec 3 to rev-5).
- memory/project/date-cutoffs.txt took the value `1` for DEVIATION_BUILDS_CUTOFF, not a date; only the ratchet at the bar caught it, and the fix needed an owner grant.
- Adding that cutoff key needed a separate widen of the `cutoff_keys_armed` drift pin (widen-6).
- A program saved under a build's `build/` folder added five lexicon verb offenders that only the bar saw.
- `ratchet.py widen` adds 1 to each widened row: right for an offence count, wrong for a line-count population such as shell-role, whose rows had to be set to their measured values by hand (widen-7, widen-8).
- The lander's own mint commit (c9e179d5 on main) names no unit, so routed_commits.py's WHOLE half reds main's own history, which remote CI grades.

Items:
1. The commit-msg hook grades a `Red-fix:` trailer against tools/gate-legs.json, by the same predicate the RANGE half uses.
2. A staged edit to a CLOSED or WONTDO spec that moves no header revision and cites no deviation record is refused at commit; and the deviation join treats an edit that changes only citation form (a figure re-pinned, the same value) as immaterial, as it already strips generated regions.
3. A date-cutoffs row's value is graded as YYYYMMDD at commit.
4. The `cutoff_keys_armed` pin is derived, or the verb that adds a `*_CUTOFF` key widens it in the same commit.
5. Lexicon grades staged .py and .sh files under memory/builds/*/build/ at commit, or recorded instruments get a declared cell of their own.
6. `ratchet.py widen` on a measured population sets the row to the measured value, not +1.
7. routed_commits.py exempts the lander's mint commits by a trailer the lander writes.

The cost rule every item must meet: it reads only the commit's own diff or message and adds under about one second to a commit. pre-commit already overruns the 2-minute default timeout on this node, so anything heavier belongs in pass legs or stays at the push boundary. Measure each item's added wall time and record it.

Coordination: three other sessions run beside this one. File ownership is exclusive: this session owns .githooks/commit-msg, .githooks/pre-commit, tools/memory-tree/commit_trailers.py, deviation_join.py, ratchet.py, routed_commits.py, tools/drift-audit/ and tools/lexicon/. Do not edit tools/roles/, tools/hooks/scratch-guard.js, tools/memory-tree/build_records.py, tools/workflows/, skills/session-kickoff/, tools/run-gates/, tools/unattended/ or tools/push-main.sh; if an item needs one, file an ask naming it instead. Land through tools/push-main.sh; the lander serializes landings, so reconcile against whatever has landed before you.

### Acceptance

each item has a suite arm or fixture seen red on main first and then green; the trailer with a parenthesised detail, the CLOSED-spec edit with no bump, a `1` in date-cutoffs and a new offender under build/ are each refused at commit; the full bar is green at the push boundary; the work lands through tools/push-main.sh.

### Gates

The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.

### Non-goals

the full bar, suites and whole-history checks stay at the push boundary; nothing here changes what a gate accepts, only when it runs, except items 2 (citation-only immateriality), 6 and 7; no change to the spec-writer role, the fold flow, the card, or the run-gates attribution (other sessions own those).
