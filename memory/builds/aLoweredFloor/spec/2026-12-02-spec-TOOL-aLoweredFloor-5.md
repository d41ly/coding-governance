# TOOL-aLoweredFloor-5 — the fork counter measures the same entry point whoever runs it

**Status:** INPROGRESS · rev-3 · 2026-12-02 · node a · Tier-2 · base d6688718 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-TOOL-aLoweredFloor-5-1-probe.md](../build/2026-12-02-build-TOOL-aLoweredFloor-5-1-probe.md) | research | — |
| [2026-12-02-build-TOOL-aLoweredFloor-5-2-acceptance-ledger.md](../build/2026-12-02-build-TOOL-aLoweredFloor-5-2-acceptance-ledger.md) | journal | — |
| [2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md](../build/2026-12-03-build-TOOL-aLoweredFloor-3-2-measurement.md) | journal | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7 |
| [2026-12-03-build-TOOL-aLoweredFloor-5-widen-1.md](../build/2026-12-03-build-TOOL-aLoweredFloor-5-widen-1.md) | widen | — |
| [2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md](../prompts/2026-12-02-prompt-TOOL-aLoweredFloor-3-brief.md) | research | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-6 |
| [2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aLoweredFloor-3-closing-diff-review-round1.md) | diff-review | TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7 |

<!-- /gen:spec-records -->

## 1. Goal

`spawn budget (forks per hot entrypoint)` is red under an agent because the counter's environment
scrub leaves `CLAUDECODE` set, so its `check-unattended` row measures a refusal and reads 0 forks.
This unit completes the scrub, so the row is counted under an agent exactly as it is in the owner's
terminal, against the same ceiling and by the same check.

## 2. Scope (IN)

- **S1** — The third pattern of the environment scrub at the top of `tools/gate-lint/fork-count.sh`
  becomes `CLAUDE*`, so the scrub covers `CLAUDECODE` as well as the session ids. The comment above
  the loop names the marker and says why a traced command must not see it. Observed by AC1, AC2
  and AC3.
- **S2** — `run_selftest` in `tools/gate-lint/fork-count.sh` gains a sixth assertion: a scratch row
  whose command stops before forking when the marker is set, run with the marker set, must count
  its five forks and pass. The `PASS` line counts six assertions. Observed by AC1.
- **S3** — The `## fork-count.sh` section of `tools/gate-lint/README.md` gains one sentence saying
  which environment families leave the process before a row runs, and that a count therefore does
  not depend on who ran it. Observed by AC4.
- **S4** — The unit's acceptance record holds the leg's own output run alone before the change and
  after it, and the three outputs of AC3's comparison. Observed by AC3 and AC5.

## 3. Non-goals (OUT)

- No edit to `memory/project/fork-ceilings.txt`. The ceiling of 809, the row's base, setup and
  command all stay as they are.
- No edit to `tools/unattended/check-unattended.sh` or to `tools/lib/suite-grant.sh`. The opt-in
  block keeps refusing a direct agent launch of that script.
- No edit to `tools/gate-legs.json`. The leg keeps its tier, its argv and its 2400 second ceiling.
- No hold, re-tier, exemption, waiver or baseline for the leg.
- No wiring of the counter's `--selftest` into a suite or a leg. No suite runs it today, and adding
  a caller is a second mechanism. It is a follow-up ask for the close to file.
- No repair of a count the completed scrub reveals as outside its ceiling's band. That is F1's
  option (b), and the ceiling is the owner's.

### Edges

none

## 4. Design

### What the code does today

Read at `d6688718`. The counter's blob is `3695d7d7`, and it is unchanged at this branch's tip.

- The scrub is `tools/gate-lint/fork-count.sh@3695d7d7:51`. Its `case` arm at `:52` unsets names
  matching `GIT_*`, `GATE_*` and `CLAUDE_*`. The comment above it gives the reason: a session's ids
  change what an entry point does, so a count would depend on who ran it.
- `CLAUDECODE` carries no underscore after `CLAUDE`, so the third pattern does not match it.
  Measured at writing with a three-name `case` probe: `CLAUDECODE` kept, `CLAUDE_CODE_SESSION_ID`
  unset.
- `tools/lib/suite-grant.sh#check_suite_grant` returns at its first line when `CLAUDECODE` is
  empty. With it set and no session id, it prints `skipped` and exits 77. Measured at writing by
  sourcing the canonical file in a subshell both ways: exit 77, and a return of 0.
- `tools/unattended/check-unattended.sh@056624de:114` calls that block before any other work. The
  `check-unattended` row of `memory/project/fork-ceilings.txt` traces exactly that script.
- So under an agent the traced command sees the marker with the session id already removed. No
  grant can admit it, typed or not, and the row reads 0 forks against 809.
- A count of 0 under a ceiling of 809 takes the stale-ceiling branch of
  `tools/gate-lint/fork-count.sh#check_budgets`, which is the red aDietedBar's measurement records.
- The other seven rows trace entry points that do not read the marker on the path a row runs. A
  grep at writing found `CLAUDECODE` in none of `tools/unattended/unattended.sh`,
  `tools/memory-tree/check-memory-hygiene.sh`, `skills/session-kickoff/manifest-check.sh` and
  `tools/check-wiring.sh`. `tools/run-gates/run-gates.sh@4d214623:3601` reads it only beside
  `GATE_SELFTESTS`, which the scrub already removes. F1's probe observes all eight rows.

The mechanism was probed at writing on a fixture, with the counter's own blob. A one-row scratch
ceilings file whose command is `[ -z "${CLAUDECODE:-}" ] || exit 77` followed by five subshells
printed `RED gamma · STALE ceiling 5 is more than 3 above the measured 0` with the marker set, and
`ok gamma · measured 5 · ceiling 5 · base 5` with it cleared.

### The change (S1)

The third pattern of the `case` arm becomes `CLAUDE*`. One pattern then covers the marker and the
ids, and any later name of that family. Nothing else in the counter moves: the calibration, the
ledger read, the two red directions and the three graded-nothing outcomes are untouched.

With the marker absent the loop unsets nothing it did not unset before, so the counter's output in
the owner's terminal and on the remote CI is byte-identical. With the marker set, the traced
command now runs as it does there.

### The selftest assertion (S2)

`run_selftest` writes one more scratch file, in the running bash's `major.minor`:

```
gamma TAB <want> TAB 5 TAB true TAB [ -z "${CLAUDECODE:-}" ] || exit 77; ( : ); ( : ); ( : ); ( : ); ( : ); : TAB 5 TAB abcdef12 TAB seeded
```

It runs this script over that file with `CLAUDECODE=1` and a session id in the child's
environment. The selftest's own process has already scrubbed both, so the assignment on the child's
command line is what stages the case. The assertion holds when the child exits 0 and prints
`fork-count: ok gamma · measured 5 · ceiling 5 · base 5`. Its `SELFTEST FAIL` line names a row
whose command stopped under the agent marker, with the exit status and the output.

The row uses five subshells and a ceiling of 5 on purpose. A surviving marker then reads 0, and 5
is more than the margin of 3 above 0, so the failing case is the stale-ceiling red the real leg
prints, not a quiet pass.

### Figures

| figure | value | kind |
|---|---|---|
| before, the leg's push run | 72.0 s, fail | PINNED, row `spawn budget (forks per hot entrypoint)` column `push_s` of aDietedBar's leg table, measured 2026-12-02 |
| before, the row | measured 0 against ceiling 809 | PINNED, aDietedBar's bar measurement record, 2026-12-02 |
| after, the leg's verdict | pass, eight rows graded | DERIVED at the close from the leg's summary line; conditional on F1 |
| after, the leg's seconds | near 171.8 s | PINNED, the leg's row of `tools/run-gates/pass-leg-evidence.txt`, window ending 2026-11-13 on node a |

The leg's seconds rise. Today it is fast because its heaviest row refuses at once. This unit buys a
true verdict, not time, and the leg stays far inside its 2400 second ceiling.

### What this does not check

- That the `check-unattended` count is inside its ceiling's band. Only a run of the real row says,
  and that is F1.
- That no other variable changes what a traced entry point does. The scrub removes three name
  families and nothing else, so `CI`, `TERM` or a harness variable of another name still reaches a
  row.
- An entry point that refuses for a reason other than the marker. It still reads a low count and
  reds as a stale ceiling, which names the row but not the cause.
- The selftest assertion proves the marker does not reach a traced command. It does not run the
  opt-in block or `tools/unattended/check-unattended.sh`.
- Nothing runs the counter's `--selftest` in a bar. Found at writing: no leg and no suite names it.

### Inventory

No file, flag, key or function is minted. The selftest's scratch row id `gamma` follows `alpha` and
`beta` in the same function.

### Files touched (estimate)

- `tools/gate-lint/fork-count.sh`
- `tools/gate-lint/README.md`

### Alternatives rejected

- **Clear the marker in the row's command, in `memory/project/fork-ceilings.txt`.** The command is
  part of the ledger key, so the row would be re-keyed through a conversion record. It fixes one
  row, and the next entry point that gains the opt-in block reads 0 again.
- **Let the session id through so a typed grant admits the row.** The leg would stay red under an
  agent with no grant, which is the case the brief names, and its verdict would depend on what the
  owner typed.
- **Exempt the fixture run inside `tools/unattended/check-unattended.sh`.** That loosens the opt-in
  block for every caller and is a non-goal of this build.
- **Hold or re-tier the leg.** A coverage move, which the brief rules out.

## 5. Production-readiness checklist

- security — N/A — no write path or surface is added. The opt-in block still refuses a direct
  agent launch of the script, and its own header lists a launch with the marker cleared as outside
  what it stops.
- perf / scale — the leg's seconds rise toward the pinned 171.8 s, as §4's figures state.
- error / empty / loading states — N/A — the three graded-nothing outcomes are untouched.
- observability — the leg log's `fork-count: ok check-unattended` line carries the measured count.
- risks — the real count may sit outside the band of 809, which F1 decides before the build.
- testing — the sixth selftest assertion, AC2's one-row fixture and AC3's three-row comparison.
- migration — N/A — no data or declaration changes shape.
- user docs — `tools/gate-lint/README.md`, S3. No page under `help/` names the counter.

## 6. Acceptance criteria

`$K` is a fresh directory under the run's scratch root. Commands run from the worktree root.

- **AC1** — When `bash tools/gate-lint/fork-count.sh --selftest` runs, it exits 0 and prints a line
  opening `PASS (6 assertions)`. With the scrub's third pattern put back to `CLAUDE_*` in a scratch
  copy beside copies of `legacy_ledger.py` and `coverage_join.py`, the copy's selftest exits 1 and
  prints a `SELFTEST FAIL` line naming the agent marker.
  Red when: the marker reaches the traced command, so the scratch row reads 0 and reds as stale.
- **AC2** — When the commands below run, the last prints
  `fork-count: ok gamma · measured 5 · ceiling 5 · base 5` and exits 0.
  ```bash
  mkdir -p "$K/root"; v=${BASH_VERSINFO[0]}.${BASH_VERSINFO[1]}
  printf 'gamma\t%s\t5\ttrue\t[ -z "${CLAUDECODE:-}" ] || exit 77; ( : ); ( : ); ( : ); ( : ); ( : ); :\t5\tabcdef12\tseeded\n' "$v" > "$K/marker.txt"
  CLAUDECODE=1 CLAUDE_CODE_SESSION_ID=fixture bash tools/gate-lint/fork-count.sh "$K/marker.txt" "$K/root"
  ```
  Red when: the scrub misses the marker. The same commands against blob `3695d7d7` printed
  `RED gamma · STALE ceiling 5 is more than 3 above the measured 0` and exited 1, measured at
  writing.
- **AC3** — When the commands below run, they print `old 1`, `new 1`, `agent 1`, then `2`, and
  neither `cmp` prints a difference. The three outputs go into the acceptance record.
  ```bash
  mkdir -p "$K/root"; git show d6688718:tools/gate-lint/fork-count.sh > "$K/fork-count.sh"
  cp tools/gate-lint/legacy_ledger.py tools/gate-lint/coverage_join.py "$K"/
  v=${BASH_VERSINFO[0]}.${BASH_VERSINFO[1]}; s='( : ); ( : ); ( : ); ( : ); ( : ); :'
  printf 'within\t%s\t5\ttrue\t%s\t5\tabcdef12\tseeded\nover\t%s\t3\ttrue\t%s\t3\tabcdef12\tseeded\nstale\t%s\t9\ttrue\t%s\t9\tabcdef12\tseeded\n' \
    "$v" "$s" "$v" "$s" "$v" "$s" > "$K/rows.txt"
  env -u CLAUDECODE bash "$K/fork-count.sh" "$K/rows.txt" "$K/root" > "$K/old.out" 2>&1; echo "old $?"
  env -u CLAUDECODE bash tools/gate-lint/fork-count.sh "$K/rows.txt" "$K/root" > "$K/new.out" 2>&1; echo "new $?"
  CLAUDECODE=1 bash tools/gate-lint/fork-count.sh "$K/rows.txt" "$K/root" > "$K/agent.out" 2>&1; echo "agent $?"
  cmp "$K/old.out" "$K/new.out"; cmp "$K/old.out" "$K/agent.out"; grep -c '^fork-count: RED' "$K/old.out"
  ```
  Red when: the new counter's verdict rows differ from the old one's on the same rows, or the
  planted over-ceiling row or stale row stops being red on the agent's path.
  fixture: the old side was run at writing and printed one `ok` row, the two `RED` rows and
  `1 passed · 2 red · 0 skipped`, identically with the marker set and cleared.
- **AC4** — When `grep -c 'CLAUDECODE' tools/gate-lint/README.md` runs, it prints 1, and the line
  sits inside the `## fork-count.sh` section.
  Red when: the sentence is absent, or names the session ids alone.
- **AC5** — When the main loop runs `bash tools/gate-lint/fork-count.sh memory/project/fork-ceilings.txt .`
  alone under an agent with no grant, before the unit's commit it prints
  `fork-count: RED check-unattended · STALE ceiling 809 is more than 3 above the measured 0`, and
  after it prints `fork-count: ok check-unattended` with a measured count and `ceiling 809`, then
  `8 passed · 0 red · 0 skipped`. Both outputs go into the acceptance record.
  Red when: the after-run still measures 0, or any of the eight rows moved once the marker left.
  permission: the leg's argv is the main loop's to run, once no other bar holds the node.
  cost: one run before and one after, near 72 s and near 172 s, both PINNED in §4's figures.
  figure: 809 and the eight rows are DERIVED from `memory/project/fork-ceilings.txt` at blob
  `16ed4d05`. The criterion stands only under F1's option (a).
- **AC6** — When the close's one push-shaped bar has run, the leg log of
  `spawn budget (forks per hot entrypoint)` holds the `fork-count: ok check-unattended` line with a
  count above 0, and the leg is not red.
  Red when: the bar's own launch of the leg carries the marker to the traced command by a path the
  solo run does not take.
  permission: the bar runs once, at the close, from the main loop.

## 7. Gates

`spawn budget (forks per hot entrypoint)` · `shell-hygiene selftest` · `lexicon naming predicates` · `spec tokens (the pass's own spec)` · `memory hygiene (the pass checks)`

New arm: tools/gate-lint/fork-count.sh · covers AC1 · the sixth `--selftest` assertion, staged RED by putting the scrub's third pattern back to `CLAUDE_*` in a scratch copy, where the `gamma` row reads 0 and reds as stale · none

The close runs the bar once, push-shaped with the self-tests held. No suite carries the counter's
`--selftest`, so the main loop observes the arm RED and GREEN by the direct check AC1 names.

## 8. Open questions

- **FACT-QUESTION · F1 — Is every row of the spawn budget inside its ceiling's band once the
  marker no longer reaches the traced command?**
  The probe reads existing artifacts at the base and builds nothing. The main loop runs it once no
  other bar holds the node:
  `env -u CLAUDECODE bash tools/gate-lint/fork-count.sh memory/project/fork-ceilings.txt .`
  - (a) It prints `8 passed · 0 red · 0 skipped`. The unit builds as written and AC5 and AC6 stand.
  - (b) It prints a `fork-count: RED` line for any row. The unit still builds S1 to S4, because the
    counter then reports a true number. The ceiling stays where it is, AC5 and AC6 are parked, and
    the red row goes to the owner with its measured count and its sites, since moving a ceiling is
    the owner's.
  Liveness: the probe can produce a negative. The same command with the marker set prints the
  stale red for `check-unattended` today, and the counter prints its over-ceiling red for a count
  above 809, as AC3's planted rows show on a fixture.
  The observation that decides is the summary line and each row's `ok` or `RED` line. A count of 0
  on any row decides nothing and is a failed probe.
  Recommendation: (a) is expected. The ceiling was last widened on 2026-11-25, eight days after
  the opt-in block landed in the script, and the registry was touched again on 2026-11-30, so both
  readings were taken where the marker was absent. That is a reading of the log, UNVERIFIED by a
  run.
  - RESOLVED (agent, 2026-12-02, delegated): (b). The probe, run by the main loop on a free node
    after the owner approved the scrub, printed `fork-count: RED check-unattended · measured 834 ·
    ceiling 809 · delta +25 · base 709` and `7 passed · 1 red · 0 skipped`; no row read 0. The
    unit builds S1 to S4, AC5 and AC6 are parked, and the red row is the owner's. The whole output
    is `build/2026-12-02-build-TOOL-aLoweredFloor-5-1-probe.md`.
    options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-02 · initial draft from brief `2026-12-02-prompt-TOOL-aLoweredFloor-3-brief`,
  item 5. Grounded at `d6688718`, with the scrub, the opt-in block and both fixtures probed at
  writing.
- rev-2 · 2026-12-02 · §8 F1 resolved (b) from the probe's output; no scope, design or criterion
  moved.
- rev-3 · 2026-12-02 · §8 F1 gains its fork record, which the commit hook's check 12 requires of
  an agent mark; nothing else moved.

## 10. Reuse audit

The seam is the counter's own environment scrub, `tools/gate-lint/fork-count.sh@3695d7d7:51`, and
its `run_selftest`, whose scratch ceilings files for the graded-nothing outcomes are the model for
S2's row. `tools/codebase-map/reuse_lookup.py` "strip the session environment before a traced
entrypoint is counted so the fork count does not depend on who ran it" returned name-stem matches
only, none of them an environment scrub, so no existing seam fits beyond the counter's own loop.
Recall's hits were the leg's earlier reds, each a ceiling widened through the ledger:
TOOL-dSkippedRecord-1, TOOL-dTotalRecall-114 and TOOL-dBoundRoles-92. None names the marker, and
TOOL-aSparedSpawn-19 is the precedent for refusing a run that graded nothing. The records and the
code agree; the one stale claim was the brief's, that a grant would turn the row green, which the
scrubbed session id rules out.

Recall terms used: `python tools/memory-recall/query.py "why does spawn budget measure zero forks under an agent and what scrubs the environment in fork-count" --terms "fork-count spawn budget fork-ceilings check_suite_grant CLAUDECODE scrub xtrace entrypoint ceiling slow-suite grant"`
