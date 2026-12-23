# TOOL-dMendedMail-15 — the test step's four contention cycles each name the limit that code enforces, and none draws the rework budget

**Status:** CLOSED · rev-4 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 4 · advances TOOL-dPlacedRequest-110 · ratified 2026-12-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-15-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-15-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dMendedMail-15-deviation-11.md](../build/2026-12-23-build-TOOL-dMendedMail-15-deviation-11.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedMail-15-deviation-12.md](../build/2026-12-23-build-TOOL-dMendedMail-15-deviation-12.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedMail-15-deviation-6.md](../build/2026-12-23-build-TOOL-dMendedMail-15-deviation-6.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedMail-15-deviation-7.md](../build/2026-12-23-build-TOOL-dMendedMail-15-deviation-7.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedMail-15-widen-1.md](../build/2026-12-23-build-TOOL-dMendedMail-15-widen-1.md) | widen | — |
| [2026-12-23-build-TOOL-dMendedMail-15-widen-2.md](../build/2026-12-23-build-TOOL-dMendedMail-15-widen-2.md) | widen | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-15-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-15-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-15-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-15-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-15-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-15-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-15-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-15-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-15-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-15-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-15-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-15-6-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-15-7-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-15-7-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-15-8-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-15-8-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 |

<!-- /gen:spec-records -->

## 1. Goal

Four cycles of the test step in `tools/loop/loop.toml` repeat on a stale verdict, a busy host or a
flaky leg. None names a bound. The build's rework budget is no answer, because the build did not cause
that work. This unit gives each cycle a limit the definition names and code enforces, with the outcome
taken when the limit is reached. Two limits exist in code and are named. The third is missing and is
built here.

## 2. Scope (IN)

- **S1** — The `item.test.verdict`, `item.test.route` and `item.test.flakes` rows of
  `tools/loop/loop.toml` take the outcomes, routes and marks §4 "The three rows" gives. No row takes a
  `draws`. Observed by AC1, AC3.
- **S2** — A repetition mark, `limits` with `on-limit`: two fields in `tools/loop/item-schema.toml`,
  their comment in `tools/loop/loop.toml`, and a rule `limit` in `tools/loop/termination.py` that grades
  them. The counted rule sets a route aside only where its limit passed that rule. Observed by AC1, AC2.
- **S3** — Two plants in `tools/loop/termination.py`, `limit-declared` and `limit-unread`, run by
  `check --selftest` with the others. Observed by AC2.
- **S4** — A verb `laps` in `tools/run-gates/verdict_flow.py` and its fixture `laps`. It counts the
  contention laps of one product state and answers whether another bar may run. Observed by AC6.
- **S5** — The unattended driver's `gates-green` item asks `laps` before it starts a bar, and starts
  none once the limit is passed. After a red bar it records the lap as the run fact `gate-laps`.
  Observed by AC7.
- **S6** — `help/loop.md`, `tools/loop/README.md`, `tools/run-gates/README.md` and
  `tools/unattended/STOPS.template.md` with its rendered copy state the mark, the verb and the stop.
  Observed by AC8.
- **S7** — The two limits that already exist, the lander's attempt count and the quiet-host wait, are
  observed as they stand and are not edited. Observed by AC4, AC5.

## 3. Non-goals (OUT)

- The four rows of `tools/loop/termination-pending.txt`. TOOL-dMendedMail-6 deletes them.
- The rules `termination.py` has today, and how it grades the pending list. S2 adds one rule and one
  way to set a route aside, and changes no other. The new rule checks that a limit is declared and
  resolves. It does not check that the limit counts the right thing: AC4 to AC7 observe that.
- A lap limit on an attended push. The lap count lives in the run's `RUN.md`, so it covers unattended
  runs only. An attended push has no such count and may re-run its bar over a flaky leg without end.
- The review cycle. TOOL-dMendedMail-14 owns the `item.review.fold` row. This unit writes three
  `item.test.` rows and the field comment, so the two edits share no line.
- `CAUSES` and `CONTENTION` in `tools/loop/budget.py`. Contention still draws nothing.
- Build rows B17 and B18, which draw `route-back` when a landing sends the build back to testing.
- The lander reading its attempt count from the policy file.
- TOOL-dWitnessedBar-28, which is DEFERRED. It makes a leg an overlay row and bounds no repetition.

### Edges

- **hands-off** `TOOL-dMendedMail-6` — the `limits` marks, the `contended` wait and the `limit` rule,
  which free the four `dWitnessedBar` test-cycle rows; that unit deletes them once S1 and S2 land

## 4. Design

Every claim about code below was read at `e0f261ed` on 2026-12-23.

### What limits each repetition today

| Mechanism | What it limits | Where |
|---|---|---|
| The lander's attempts, default 3 | one `--land` call's re-prepare and re-gate after a race | `tools/push-main.sh#cmd_land`, `GOV_PUSH_MAIN_MAX_RETRIES` |
| The same-tree re-run | once per red leg, inside one bar; it moves no verdict | `tools/run-gates/run-gates.sh`, `GATE_RERUN` |
| TREE MOVED | the bar runs once more, then the close stops | the `gates-green` item of `tools/unattended/unattended.sh#dod_met` |
| The quiet-host wait | `flow.wait-ceiling` hours, then an owner line | `tools/run-gates/verdict_flow.py#cmd_quiet_rerun` |
| `verdict.flakes.entry` and `verdict.flakes.release` | when a flaky leg is held and released, never how often a build re-enters | `tools/run-gates/verdict_flow.py#derive_flake_holds` |
| `flow.route-backs`, default 3 | returns to one item, counted only off budget draws | `tools/loop/budget.py#count_returns` |
| `runtime.no-progress`, `runtime.refusal-repeats` | journal lines, and one act's refusals | `tools/runtime/progress.py`, `tools/runtime/breaker.py` |

So a stale verdict and a contended red each have a real limit. A flaky re-entry has none: the driver
returns the item unmet, and the next `--close` runs another bar, without end. A quarantine does not
stop it inside the build, because a hold is an ask read at the default branch's tip.

The flow design already names the number for the missing one. `test.flakes` reads "Each re-entry counts
against `flow.route-backs`"
(`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-flow-steps.md`), and
TOOL-dWitnessedBar-8 left that counting to the loop engine, where nobody built it.

### The four decisions

| Cycle | Limit | Enforced by | Outcome at the limit |
|---|---|---|---|
| flakes, select, verdict, route, flakes | `flow.route-backs` returns on one product state, on the `held` route | `laps` (S4), asked by the driver (S5) | `non-converging`: no bar starts and an ask is filed per leg |
| flakes, verdict, route, flakes | the same count, on the `recorded` and `retried` routes | the same | the same |
| merge, select, verdict, merge | the lander's `GOV_PUSH_MAIN_MAX_RETRIES` attempts, on the `stale` route | `cmd_land`, as it stands | `overtaken`: the lander exits 1 saying the attempts are exhausted |
| route, verdict, route | `flow.wait-ceiling` hours: `contended` is a wait of the route item on itself | `cmd_quiet_rerun`, as it stands | `no-quiet-host`: an owner line, filed as a HIGH ask |

The first two cycles are decided apart because their routes differ. `held` re-enters selection and is
taken only under `quarantine`. `recorded` and `retried` re-enter the verdict under the other two values
of `verdict.flakes`. They share one count because one build can meet both, and two counts would double
the limit.

**Why the fourth cycle goes away.** The code never answers a contended red with a new verdict. It
re-runs that leg once, alone, and re-routes the row by what it read. The definition's route to
`item.test.verdict` was wrong. A red on the quiet host then takes its own class's outcome. A green one
is a leg red and then green on one tree, which is `nondeterministic`, so it goes to `item.test.flakes`
and is counted there.

**Past the lander's limit.** A second `--land` call starts a fresh count. The definition covers that
return by `item.deploy.land`'s `refused`, build row B18, which is already a counted row.

### The three rows

Only the changed keys are shown. The other keys of each row stay as they are.

```toml
# item.test.verdict
outcomes = ["green", "red", "stale", "overtaken"]
routes = { green = "item.test.seen-red", red = "item.test.route", stale = "item.test.merge", overtaken = "stand-in:{prefix}/memory-tree/backlog.py" }
limits = { stale = "{prefix}/push-main.sh#GOV_PUSH_MAIN_MAX_RETRIES" }
on-limit = "overtaken"

# item.test.route
outcomes = ["nondeterministic", "own", "contended", "no-quiet-host", "dead-probe", "inherited", "non-blocking"]
# in routes, contended moves and no-quiet-host joins; the other five are unchanged
routes = { contended = "item.test.route", no-quiet-host = "stand-in:{prefix}/memory-tree/backlog.py" }
waits = ["contended"]
deadline = "policy.flow.wait-ceiling"
on-deadline = "no-quiet-host"

# item.test.flakes
outcomes = ["held", "recorded", "retried", "non-converging"]
routes = { held = "item.test.select", recorded = "item.test.verdict", retried = "item.test.verdict", non-converging = "stand-in:{prefix}/memory-tree/backlog.py" }
limits = { held = "policy.flow.route-backs", recorded = "policy.flow.route-backs", retried = "policy.flow.route-backs" }
on-limit = "non-converging"
```

`non-converging` with that target is what `item.build.reuse-check` already declares.

### The mark and its rule

`limits` maps an outcome to the limit on taking its route. `on-limit` is the outcome taken past it. The
pair mirrors `deadline` and `on-deadline`, for a count instead of a time. A limit has two forms:

- `policy.<key>`, where `<key>` is a catalogue row whose type is in
  `tools/policy/policy.py`'s `LOOP_BOUND_TYPES`. `read_deadline_keys` in `termination.py` takes the
  types as an argument and serves both rules.
- `{prefix}/<file>#<NAME>`, a constant in a shipped script. Over gov's composition the file must exist
  and hold `<NAME>` as a whole word. Over any other composition only the form is graded, since an
  adopter may not install the lander.

The rule `limit` joins `RULES` after `wait`. It reports an item whose `limits` names no outcome of its
own set, whose limit has neither form or does not resolve, or whose `on-limit` is absent, is a key of
`limits`, or is in `waits`. `derive_counted_graphs` sets a route aside only where `limits` holds its
outcome and that entry passed the rule. A bad limit therefore gives two findings, `limit` and `counted`.
Both fields land with no `widens`, as `draws` does, so no overlay can patch gov's.

### The lap count

A lap is a red bar of this build that only contention blocked. `verdict_flow.py` reads it off the
routing record: every blocking row routes `flakes` or `quiet-rerun`, and at least one is `flakes` or a
`quiet-rerun` whose state is final. A row still reading `rerun waiting` is no lap, because its deadline
bounds it. A bar with an own red beside a flake is no lap either: that red goes back through building,
which draws.

Laps count per product state. The state is the build's newest commit that is no merge, is not on the
advertised tip R, and touches a path outside the memory root:
`git rev-list -n1 --no-merges HEAD ^<R> -- . ':(exclude)<memory root>'`, or `-` for none. The records a
red close commits do not move it, and neither does re-preparing the merge. A fix does, so a build that
fixes its flaky leg starts a new count.

```
verdict_flow.py laps --rev <R> --records <memory root> [--held=<fact>] [--run <run dir>]
  without --run   prints `laps  <n> of <limit>  <state>`; exit 0, a bar may run
                  exit 3 where n > limit, with one `spent  <leg>` line per leg of the last lap
  with --run      prints `laps  fact <state> <n> <run id> · <leg> · <leg>` for a lap, else `laps  none`
```

`--held` is the fact as stored, `<state> <n> <run id> · <leg> · <leg>`, its legs parted by ` · `. A
fact naming another state counts as 0. The limit is `flow.route-backs` read at R through
`read_policy_at`, so a run that raises it on its own branch gains nothing. No policy kit reads the
default 3. A read that fails refuses, exit 2. The comparison is `count_returns`' own, more than the
limit, so under the default the fourth lap is the last bar.

The driver holds two thin functions. `check_gate_laps` runs just before the runner is started, on the
first try, and never where the push boundary answered `covered`. On exit 3 it leaves the item unmet,
starts no bar, sets `DOD_OUT` to the count, the legs and the ways out, and files one HIGH ask per leg
through `write_leg_ask` in the form `contention laps spent: leg`. On exit 2 it also leaves the item
unmet and starts no bar, naming the refusal, so a count that cannot be read is never read as zero. Where
no run-gates kit or python resolves, it says so and the bar runs as today, as `run_verdict_route` does:
with no kit there is no routing record and so no lap. `write_gate_laps` runs where
`read_gates_record` answers `other`. It stores the printed fact with `set_fact` and stages the record.
The fact is used because a run record does not last: the runner keeps the newest five of a worktree
(`GATE_RUN_KEEP`, `tools/run-gates/run-gates.sh@e0f261ed:2835`).

The ways out are a commit that fixes the leg, the owner raising `flow.route-backs`, or the run's own
abort.

### The lander probe

AC5 runs this from the repository top. Its remote moves during every gate.

```bash
src=$PWD; t=$(mktemp -d)
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@e GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@e
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.autocrlf GIT_CONFIG_VALUE_0=false
printf 'r="git -C %s/racer"\n$r pull -q; $r commit -q --allow-empty -m race; $r push -q origin main\n' "$t" > "$t/stub.sh"
export GOV_GATE_CMD="bash $t/stub.sh" GOV_GATE_CMD_TEST=1 GOV_DEFAULT_BRANCH=main
git init -q --template= --bare "$t/remote.git"; git init -q --template= "$t/work"; cd "$t/work" || exit 2
mkdir -p tools .githooks; cp "$src/tools/push-main.sh" tools/; cp "$src/.githooks/pre-push" .githooks/
h=$(git rev-parse --path-format=absolute --git-common-dir)/gov/hooks
mkdir -p "$h"; cp .githooks/pre-push "$h/"; git config core.hooksPath "$h"
git add -A; git commit -q -m init; git branch -M main; git remote add origin "$t/remote.git"
git push -q --no-verify origin main; git -C "$t/remote.git" symbolic-ref HEAD refs/heads/main
git clone -q "$t/remote.git" "$t/racer"; git worktree add -q "$t/wt" -b feat main; cd "$t/wt" || exit 2
echo u1 > src-u1.txt; git add src-u1.txt; git commit -q -m "TOOL-tFix-1: unit one"
bash tools/push-main.sh --prepare --slug tFix >/dev/null 2>&1
bash tools/push-main.sh --land --slug tFix 2>&1 | grep -E 'attempt [0-9]+/|moving faster'; echo "exit ${PIPESTATUS[0]}"
```

### Inventory

| Identifier | Cell |
|---|---|
| `limits`, `on-limit` | item fields, no cell |
| `overtaken`, `no-quiet-host` | outcome words, no cell |
| `check_limit`, `read_bound_keys` (renames `read_deadline_keys`) | python functions |
| `derive_lap_legs`, `derive_lap_state`, `cmd_laps`, `run_fixture_laps` | python functions |
| `check_gate_laps`, `write_gate_laps` | shell functions |
| `gate-laps` | run fact, no cell |
| `limit-declared`, `limit-unread` | plant names, no cell |
| `contention laps spent: leg` | ask form, no cell |

### Files touched (estimate)

- `tools/loop/loop.toml`
- `tools/loop/item-schema.toml`
- `tools/loop/termination.py`
- `tools/loop/README.md`
- `tools/run-gates/verdict_flow.py`
- `tools/run-gates/README.md`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/STOPS.template.md`
- `memory/guides/UNATTENDED-STOPS.md`
- `tools/push-main.test.sh`
- `help/loop.md`
- `memory/map/generated/symbols.json`, written by its generator, with the rows of the functions this
  unit adds
- `tools/run-gates/selftest-budgets.txt`: the `loop termination` row counts the two new plants, and the
  `push-main self-test` and `unattended driver selftest shard 8/8` rows rise by 1.5 times each new
  arm's reading alone
- `memory/project/shell-role.txt` and `memory/project/spawn-idiom-sites.txt`, under two widen records of
  this unit: the `shell-role` rows of `tools/push-main.test.sh`, `tools/unattended/unattended.sh`,
  `tools/unattended/unattended.test.sh` and `tools/runtime/resume-tick.sh` and two `spawn-idiom-sites`
  rows take the growth of units 9, 10 and 15, and one `spawn-idiom-sites` row falls

### Alternatives rejected

- **`draws` on the stale route.** It charges the build for another build's landing, which
  `tools/loop/budget.py#classify_repeat` calls contention.
- **One count for all four cycles.** The lander and the quiet-host wait already have limits of their
  own, and a second number over either would be a limit no code reads.
- **Counting laps from the flake records.** Under `retry-only` none is written, and a contended leg has
  no re-run row in one.
- **Refusing on a repeated tree hash.** Each red close commits its records, so the tree always moves.

## 5. Production-readiness checklist

- security — the limit is read at the advertised tip, never from the run's own tree. `laps` writes
  nothing; the driver writes one fact through `set_fact`, which refuses a line break.
- perf / scale — one short python call before a bar and one after a red one. A bar takes minutes.
- error / empty / loading states — no fact, or a fact of another state, reads as no laps. A fact that
  does not parse is refused and named, and the close starts no bar. A run record with no routing file is no lap.
- observability — the driver prints the `laps` line on every close, and the fact stays in `RUN.md`.
- risks — a run could restart the count by committing any product file. That commit needs a dispatched
  pass, and a repeated pass draws. The rule checks that a limit exists and resolves, not that its code
  counts the right thing; AC4 to AC7 observe that.
- testing — AC1 to AC8 are direct probes; §7 names the arms.
- migration — additive. A build pinned to an older composition keeps its rows, and the pending list
  excuses its cycles until TOOL-dMendedMail-6 lands. `read_live_builds` in `termination.py` found no
  live build on 2026-12-23. Reverting the commit restores today's behaviour, and a leftover `gate-laps`
  fact has no reader.
- user docs — `help/loop.md` gains the two fields, the rule and the two plants (S6).

## 6. Acceptance criteria

- **AC1** — When `python -c "import sys; sys.path.insert(0,'tools/loop'); import termination as t; c=t.read_termination_inputs('.'); g=lambda: [t.render_cycle(x) for e in t.derive_counted_graphs(c) for x in t.scan_cycles(e) if any(n.startswith('item.test.') for n in x)]; c['pending']=[p for p in c['pending'] if 'item.test.' not in p['subject']]; print(g(), [f[:2] for f in t.check_termination(c) if 'item.test.' in f[1]])"`
  runs with the change committed, it prints `[] []`: each of the four cycles is gone from the counted
  graph with its row out of the in-memory pending list, and no other finding names a test item.
  Red when: a mark is dropped. In a scratch clone holding S1 and a bare set-aside, dropping `limits`
  from the verdict row brought back the merge cycle, dropping it from the flakes row brought back both
  flakes cycles, and dropping `waits` from the route row left the route item cycling on itself.
  figure: the empty lists are DERIVED at observation; at `e0f261ed` the four cycles are held.
- **AC2** — When `python tools/loop/termination.py --fixture --plant limit-declared` and `--plant limit-unread`
  run, each exits 0 and closes `held`. The first adds `limits` naming `policy.flow.route-backs` and an
  `on-limit` to the plant stage's retry route and owes no finding. The second names a key the catalogue
  lacks and owes one `limit` and one `counted` finding.
  Red when: the counted rule sets a route aside on the mark alone, without its limit resolving.
- **AC3** — When `python -c "import sys; sys.path.insert(0,'tools/loop'); import loop_lib as l, pathlib; r={x['tag']:x for x in l.read_definition(pathlib.Path('tools/loop'))[0]['item']}; [print(k, r[k].get('limits'), r[k].get('on-limit'), r[k].get('waits'), r[k].get('deadline'), r[k].get('on-deadline'), 'draws' in r[k]) for k in ('item.test.verdict','item.test.route','item.test.flakes')]"`
  runs, it prints the values of §4 "The three rows", each line ending `False`; and
  `python -c "import sys; sys.path.insert(0,'tools/loop'); import budget; print(*budget.CAUSES)"` prints
  `route-back fix-pass review-round re-dispatch research`, the causes at `e0f261ed`.
  Red when: a row draws on the rework budget, or a cause is added to it for contention.
- **AC4** — When `python tools/run-gates/verdict_flow.py --fixture contended-pair` runs, it exits 0 and
  prints `owner  slow leg  contended, no quiet host within 72 h` for the leg routed 73 hours before and
  `awaiting quiet host  slow leg` for the one at 71; and `grep -c "contended red, no quiet host: leg" tools/unattended/unattended.sh`
  prints at least 1, the ask the driver files on that line.
  Red when: the wait ignores its ceiling, or its end is filed nowhere.
- **AC5** — When the script of §4 "The lander probe" runs, it prints `attempt 1/3`, `attempt 2/3` and
  `attempt 3/3` lines, then `moving faster than the gate (3 attempts exhausted)`, then `exit 1`.
  Red when: a race does not count as an attempt, so the lander re-prepares without end.
  cost: about 31 s, PINNED, measured on 2026-12-23 on node d.
  fixture: the script builds its own repositories in a temporary directory.
- **AC6** — When `python tools/run-gates/verdict_flow.py --fixture laps` runs, it exits 0 over these
  planted cases: under a limit of 3, three laps on one state answer exit 0 and a fourth answers exit 3
  naming its leg; a records-only commit keeps the count; a product commit restarts it; an own red beside
  a flake, and a row reading `rerun waiting`, are no lap; `rerun ok` and `rerun owner` each are one.
  Red when: the state is the tree hash, so every close restarts the count, or the comparison is off by
  one from `count_returns`.
- **AC7** — When `check_gate_laps` is sliced out of `tools/unattended/unattended.sh` with
  `sed -n '/^check_gate_laps() {/,/^}/p'` and run in a bash that stubs its kit resolver, `write_leg_ask`
  and a `laps` that exits 3 with one `spent  slow leg` line, it returns 1, `DOD_OUT` names `slow leg`
  and `flow.route-backs`, and the ask stub was called once. With the stub exiting 2 it returns 1, and
  with it exiting 0 it returns 0. And
  `grep -n "check_gate_laps\|GATE_FULL=1 \"\${_genv" tools/unattended/unattended.sh` lists the call on a
  lower line than the runner's start.
  Red when: the verb's exit 3 is only printed, so the bar starts anyway.
- **AC8** — When `grep -c "on-limit" help/loop.md tools/loop/README.md` and
  `grep -c "gate-laps" tools/unattended/STOPS.template.md memory/guides/UNATTENDED-STOPS.md` and
  `grep -c "verdict_flow.py laps" tools/run-gates/README.md` run, every count is at least 1.
  Red when: a page still lists the fields, facts or verbs without the new ones.

## 7. Gates

`loop definition` · `loop transition tables` · `loop termination` · `push-main self-test` · `run-gates canary` · `lexicon naming predicates` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test`

The held legs run only on the owner's typed opt-in, else each is named OWED. `loop termination` stays
red until TOOL-dMendedMail-6 deletes the landed rows. No unattended suite runs in this build, so that
arm is written and named OWED.

New arm: tools/loop/termination.py · covers AC2 · the plants `limit-declared` and `limit-unread`, seen red with the set-aside taken on the mark alone · none
New arm: tools/push-main.test.sh · covers AC5 · a remote that moves during every gate, seen red with the attempt count left where it was after a race · `FLOOR_ASSERTIONS` raised by its row
New arm: tools/unattended/unattended.test.sh · covers AC7 · a run whose `gate-laps` fact is past the limit, its close starting no bar, seen red with the call removed · the suite's own floor, where it carries one

## 8. Open questions

- **F1 — How does the definition mark a repetition that is limited but draws no budget?** The stale and
  flaky routes need one, and today `termination.py` sets a repeating route aside only for a budget
  draw. TOOL-dMendedMail-14 rejected a new way for its own row, because that row's second pass can
  never run. These passes do run, up to their limit.
  - (a) The graded `limits` and `on-limit` pair of §4. It adds one rule and one way to set a route
    aside, and only for a limit that resolves. The definition keeps the true routes.
  - (b) `draws` with the cause `route-back` on the flaky routes, and a draw in the driver. It needs no
    new rule, but it spends the rework budget on a flake the build may not have caused, and it leaves
    the stale route unmarked.
  - (c) Route `stale`, `held`, `recorded` and `retried` to a stand-in, the tool that repeats today.
    `termination.py` stays untouched, but the definition then says the program ends where it repeats,
    and a limit later removed from the code would show nowhere.
  - Recommendation (a). It is the only one that keeps the routes true and charges nothing.

  RESOLVED (agent, 2026-12-23, delegated): (a), by the driver, under
  `handoff.py owner-question --kind fork`, which printed `resolve`. It is the only option that keeps the
  definition's routes true and charges the build nothing. It leaves every existing rule of
  `termination.py` in place, and a route is set aside only where its limit resolves. The ranking leaves
  out (b), because the brief rules out charging the rework budget for work the build did not cause.
  options: (a) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §3 §8 · F1 resolved to (a) by the driver, with its fork record; the non-goals
  state what the `limit` rule does not check and that the lap limit covers unattended runs only; the
  edge to TOOL-dMendedMail-6 names what its rev-2 consumes; the header is ratified. No mechanism,
  scope or criterion moved.
- rev-3 · 2026-12-23 · §4 · folds `2026-12-23-build-TOOL-dMendedMail-15-deviation-6`, the lap fact
  parting its legs with ` · `, `2026-12-23-build-TOOL-dMendedMail-15-deviation-7`, Files touched naming
  the regenerated `symbols.json`, and `2026-12-23-build-TOOL-dMendedMail-15-deviation-11`, Files touched
  naming the suites' budget rows that move with their new arms.
- rev-4 · 2026-12-23 · §4 · folds `2026-12-23-build-TOOL-dMendedMail-15-deviation-12`, Files touched
  naming the shell and idiom registries that take the build's growth.

## 10. Reuse audit

No scout record of dMendedMail names this unit, so the seams were found by reading. This unit extends
the `wait` rule's shape and its `read_deadline_keys` in `tools/loop/termination.py`, the routing record
reader `read_routing` and the policy reader `read_policy_at` in `tools/run-gates/verdict_flow.py`, the
comparison of `tools/loop/budget.py#count_returns`, and the driver's `set_fact` and `write_leg_ask`.
For the lap count itself no existing seam fits: `count_returns` counts budget draws alone, and a search
of `tools/` for `CONTENTION`, `contended`, `nondeterministic` and `retry-only` found no counter of a
build's re-entries. The query below returned TOOL-dDeclaredLoop-30, TOOL-dDeclaredLoop-33 and the
sibling TOOL-dMendedMail-6, and no other bound on these cycles.

Recall terms used: `python tools/memory-recall/query.py "how is a contention repetition of the test step bounded without drawing the rework budget" --terms "contention stale verdict flow.route-backs rework budget nondeterministic quiet-rerun flow.wait-ceiling counted edge termination-pending scan_cycles GOV_PUSH_MAIN_MAX_RETRIES test.flakes"`
