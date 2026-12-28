# TOOL-aSparedStart-3 — the process monitor's hook ends inside its pack's budget and always leaves its stamp

**Status:** CLOSED · rev-2 · 2026-12-28 · node a · Tier-1 · base 7bc5c93d · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aSparedStart-3-deviation-3.md](../build/2026-12-27-build-TOOL-aSparedStart-3-deviation-3.md) | deviation | — |
| [2026-12-27-build-TOOL-aSparedStart-3-widen-4.md](../build/2026-12-27-build-TOOL-aSparedStart-3-widen-4.md) | widen | — |
| [2026-12-28-build-TOOL-aSparedStart-1-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aSparedStart-1-acceptance-ledger.md) | log | TOOL-aSparedStart-1 TOOL-aSparedStart-2 |
| [2026-12-28-build-TOOL-aSparedStart-1-agent-ledger.md](../build/2026-12-28-build-TOOL-aSparedStart-1-agent-ledger.md) | log | TOOL-aSparedStart-1 TOOL-aSparedStart-2 |
| [2026-12-28-build-TOOL-aSparedStart-1-reuse-scout.md](../build/2026-12-28-build-TOOL-aSparedStart-1-reuse-scout.md) | research | TOOL-aSparedStart-1 TOOL-aSparedStart-2 |
| [2026-12-28-build-TOOL-aSparedStart-1-role-metrics.tsv](../build/2026-12-28-build-TOOL-aSparedStart-1-role-metrics.tsv) | log | TOOL-aSparedStart-1 TOOL-aSparedStart-2 |
| [2026-12-28-build-TOOL-aSparedStart-1-runlog-7efd9280.md](../build/2026-12-28-build-TOOL-aSparedStart-1-runlog-7efd9280.md) | log | TOOL-aSparedStart-1 TOOL-aSparedStart-2 |
| [2026-12-27-prompt-TOOL-aSparedStart-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-1-brief.md) | research | TOOL-aSparedStart-1 TOOL-aSparedStart-2 |
| [2026-12-27-prompt-TOOL-aSparedStart-1-fold.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-1-fold.md) | research | TOOL-aSparedStart-1 TOOL-aSparedStart-2 |
| [2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md) | diff-review | TOOL-aSparedStart-1 TOOL-aSparedStart-2 |
| [2026-12-27-review-TOOL-aSparedStart-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round2.md) | diff-review | TOOL-aSparedStart-1 TOOL-aSparedStart-2 |

<!-- /gen:spec-records -->

## 1. Goal

`procmon-hook.js` bounds its census at 90000 ms and each `tether.py` run at 20000 ms, while its packs allow
10000 ms after a call and 30000 ms at session start. On a busy machine the dispatcher therefore kills the hook
first. Nothing is said, no throttle stamp is written, and the next call pays the whole wait again. This unit
gives the whole run one deadline inside the pack's budget, so a slow census costs one call per window and is
reported.

## 2. Scope (IN)

- **S1** — `tools/process-monitor/procmon-hook.js` reads the budget of the pack that serves the event, from the
  `budget-ms` of the fragment beside the hook: `procmon-session.fragment.json` for `SessionStart`,
  `procmon-hook.fragment.json` for any other event. Observed by AC4, AC5.
- **S2** — One deadline covers the run: that budget less `MARGIN_MS`, counted from the start of the node process.
  `runPython` gives each child the smaller of the caller's own bound and what is left. It does not start a child
  that would get less than `LEAST_CHILD_MS`. Observed by AC1, AC3, AC4.
- **S3** — A child that was cut off is reported with the bound it really had, and a child that was not started is
  reported as such, by the owner half and by the census half. Observed by AC1, AC3.
- **S4** — The throttle stamp is written on every one of these paths, still after the work. Observed by AC1, AC2,
  AC3.
- **S5** — A run whose children answer in time prints exactly what it prints today. Observed by AC6.
- **S6** — The suites. `tools/process-monitor/selftest.py` gains one arm. In
  `tools/process-monitor/adopt-process-monitor.test.sh` the hung-census arm moves to the new bound, and the arms
  that take a real census run a copy of the kit with raised budgets. NOT OBSERVED by a criterion: section 6
  declares the arms, and the main loop observes them at the close.
- **S7** — The words. `help/process-cleanup.md` and `tools/process-monitor/README.md` say what the hook prints
  when the census is too slow, and what is then not reported. Observed by AC7.

## 3. Non-goals (OUT)

- No change to a `budget-ms`, class, failure mode or matcher of either pack, nor to `runtime.hook-failure`.
- No change to how long a census takes, nor to `census.py`, `reap.py` or `tether.py`.
- No stamp before the work. Written first, a hook that crashes would throttle itself and read as a clean tree.
- No background process that finishes the census after the hook has ended.
- No conf key or environment variable for the margin, and no second read of the rendered pack table.
- No new version number: kit versions are minted at the landing.

## 4. Design

### The deadline

| Name | Value | Why |
|---|---|---|
| `MARGIN_MS` | 2000 | covers what the hook's clock cannot see, and the end of the run |
| `LEAST_CHILD_MS` | 1000 | below it a python start and a process-table read cannot both fit |
| `DEFAULT_BUDGET_MS` | 10000 | the fragment is absent or carries no positive number; `dispatch.js#readVerdict` falls back to the same figure |

The dispatcher counts from its spawn, the hook from its own `process.uptime()`. The gap between the two, plus the
time the kill of a child overran, was 72 to 158 ms on a quiet node over five runs (PINNED 2026-12-27). The margin
leaves more than ten times that for a busy one. After a call the children then share just under 8000 ms, above the
5327 ms census of the brief.

`main` works the deadline out after the throttle check, so the throttled path reads nothing new. It passes the
deadline to `runOwnerHalf`, which passes it to `runTether`, and to the census call:

```js
/** The `budget-ms` of the pack that serves this event, off the fragment beside this hook. */
function readBudgetMs(sessionStart) { /* a positive number, else DEFAULT_BUDGET_MS; never throws */ }

// main, past the throttle check, in ms of process.uptime()
const deadline = readBudgetMs(sessionStart) - MARGIN_MS

function runPython(args, opts, deadline) {
  // for each launcher, worked out again, since an earlier one took time:
  //   timeout = Math.min(opts.timeout, Math.floor(deadline - process.uptime() * 1000))
  //   timeout < LEAST_CHILD_MS -> return { error: { code: 'NO_TIME' } }, starting nothing
  //   done = spawnSync(...); done.timeout = timeout, the bound this child really had
}
```

Three facts about `spawnSync`, probed on node v24.22.3, fix the shape:

- A `timeout` of 0 means no bound at all, so a spent deadline must never reach it. The floor sees to that.
- A negative or fractional `timeout` throws `ERR_OUT_OF_RANGE`. `process.uptime()` is fractional, hence the
  `Math.floor`. A throw from the census call would leave `main` with no stamp and a non-zero exit.
- A child that is cut off returns at once, even where a process it started lives on.

`CENSUS_BOUND_MS` and `TETHER_BOUND_MS` keep their values and stay the callers' own bounds. The existing arm
`test_hook_halves_are_independent` replaces the text `TETHER_BOUND_MS = 20000`, so that text stays unique.
`readBudgetMs` joins `module.exports`.

### What is printed

`<n>` is `done.timeout` in seconds, which `renderSeconds` cuts down to one decimal and never rounds up. So 2000 still
reads `2 s`, and a bound just under 8000 ms reads `7.9 s` and not `8 s`: the line never names more time than the child
had. Neither new text holds the word `watcher`, whose absence `leak_shapes.py#run_heartbeat_missing` reads as a silent
owner half.

| Outcome | Owner half, where it now names the failure | Census half, the whole line |
|---|---|---|
| cut off | `no answer within <n> s` | `process-monitor: could NOT run — the census did not answer within <n> s` |
| not started | `no time was left to start it` | `process-monitor: could NOT run — no time was left to start the census` |

Every other line is unchanged. The census half reaches `writeStamp` on both rows, through the branch that already
handles a census that failed.

After a call, a `tether.py` that hangs uses the whole deadline and the census is not started. At session start its
own 20000 ms bound leaves the census just under 8000 ms. A plain registration took 956 to 1576 ms on a node whose
census took 13842 to 16172 ms (PINNED 2026-12-27), so a slow machine still starts its watcher.

### The suites

The brief's file list omits `adopt-process-monitor.test.sh`, and that suite would go red without an edit:

- `test_hung_census_does_not_block_the_hook` fails a hook that returns in under 10000 ms. Copy the shipped
  `procmon-hook.fragment.json` beside its copied hook. Then require exit 0, at least 5000 ms, at most 10000 ms, the
  new census line and the stamp. This is the one arm over the shipped budget. Its clock counts whole seconds, so the
  upper test admits a reading of 10.
- `test_clean_is_silent`, `test_hook_reports_a_flagged_row` and the arms beside them take a real census of the
  machine, which took 13842 to 16172 ms (PINNED 2026-12-27). Their subject is what an answer prints. Point `HOOK` at a copy
  of the kit under `$WORK` whose two fragments carry `"budget-ms": 90000`. A probe of a copied kit over a clean
  fixture root printed nothing and wrote its stamp, as the original does.

`HookFixture` in `selftest.py` copies the two shipped fragments beside its hook, and takes an optional pair of
budgets to write into them. The new arm is `test_hook_ends_inside_its_budget`. It stages 5000 ms after a call and
7000 ms at session start, so its three waits add about 11000 ms to the suite.

### Files touched (estimate)

- `tools/process-monitor/procmon-hook.js`
- `tools/process-monitor/selftest.py`
- `tools/process-monitor/adopt-process-monitor.test.sh`
- `tools/process-monitor/README.md`
- `help/process-cleanup.md`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator

In `help/process-cleanup.md` the table of session lines gains one row for `could NOT run`: the census failed or was
too slow, the next try comes after the throttle window, and `reap.py --sweep --dry-run` answers by hand. In the
README, "What this kit does NOT check" gains one bullet. On a machine whose census takes longer than the call pack
allows, the report after a call lists no old process, and the one at session start has the larger budget.

### Bug classes

- `fixture-passes-by-finding-nothing` — a hook that never started the census also ends early, so each arm reads a
  mark the stub leaves when it starts.
- `staged-break-substitutes-a-synthetic-value` — the new `selftest.py` arm stages small budgets, so one arm must
  run over the shipped fragment.
- `refusal-message-prints-a-figure-its-check-does-not-compare` — the printed seconds must be the bound the child
  had, not the constant.
- `fixture-inherits-ambient-machine-state` — an arm that takes a real census reads the machine's load once the
  bound is short.

### Alternatives rejected

- Lower the two constants to fit 10000 ms. Session start has 30000 ms, and two children share one budget, so no
  pair of constants is right for both events.
- Read the budget from `.claude/hook-packs.json`. It is rendered from the same fragments, and the hook already
  finds its siblings through `__dirname`.
- Raise the pack's budget. A call would then wait longer, which the brief rules out.

## 5. Acceptance criteria

The fixture is a scratch repository made by `git init`, with `.process-monitor.conf` copied from
`process-monitor.template.conf`. Its own `tools/process-monitor/` holds the hook, both shipped fragments, and stubs
for `reap.py` and `tether.py` that append to a mark file when they start. The payload arrives on stdin with a valid
`session_id`, and `CLAUDE_PROJECT_DIR` names the fixture. Before each criterion the stamp and the marks are
removed, unless it says otherwise.

- **AC1** — When `node tools/process-monitor/procmon-hook.js` gets a `PostToolUse` payload, a fresh heartbeat of zeros is in place
  and the `reap.py` stub sleeps 60000 ms, the hook exits 0 in under 10000 ms. It prints one line,
  `process-monitor: could NOT run — the census did not answer within <n> s` with `<n>` under 8, and
  `.git/procmon-stamp` exists.
  Red when: the census keeps its own 90000 ms bound, as at 7bc5c93dee, where a parent that kills at 5000 ms saw no
  line and no stamp.
- **AC2** — When `node tools/process-monitor/procmon-hook.js` gets a second `PostToolUse` payload right after AC1, with nothing
  removed, it prints nothing and the `reap.py` stub's mark count stays 1.
  Red when: the path that reports a cut-off census returns before `writeStamp`.
- **AC3** — When the `tether.py` stub sleeps 60000 ms, no heartbeat exists and the session record is older than a
  minute, `node tools/process-monitor/procmon-hook.js` on a `PostToolUse` payload exits 0 in under 10000 ms. Its first line ends
  `starting it again failed: no answer within <n> s` with `<n>` under 8. Its second is
  `process-monitor: could NOT run — no time was left to start the census`. `reap.py` left no mark, the stamp
  exists, and a second call leaves the `tether.py` mark count at 1.
  Red when: the census is started with a `timeout` of 0, or a spent deadline throws before the stamp.
- **AC4** — When the `reap.py` stub sleeps 60000 ms and `node tools/process-monitor/procmon-hook.js` gets a `SessionStart` payload, it
  ends in under 30000 ms and the `<n>` of its census line is above 20.
  Red when: both events read `procmon-hook.fragment.json`.
- **AC5** — When a `node -e` line in the fixture requires the hook and prints `readBudgetMs(false)` and
  `readBudgetMs(true)`, it prints 10000 and 30000. With `procmon-session.fragment.json` removed, and again with it
  holding a lone brace, both read 10000.
  Red when: a missing or unreadable fragment throws, or leaves the run with no deadline.
  figure: both are DERIVED from the shipped fragments' `budget-ms` when observed.
- **AC6** — When the `reap.py` stub prints `ORPHAN x`, and again when it prints nothing, the output of
  `node tools/process-monitor/procmon-hook.js` is byte-equal to that of the same file as `git show` gives it at
  7bc5c93dee, run in the same fixture. The first is the flagged list, the second is empty.
  Red when: the new bound or its text reaches a run whose children answered in time.
- **AC7** — When `grep -n "could NOT run" help/process-cleanup.md` and
  `grep -n "budget" tools/process-monitor/README.md` run, each prints the line section 4 describes.
  Red when: the hook's new line has no row in the help page's table.

## 6. Gates

`process-monitor census selftest` · `process-monitor adopter selftest` · `process-monitor wiring` · `govkit selftest` · `recall floor` · `recall floor arms` · `docs` · `lexicon naming predicates` · `memory hygiene`

New arm: tools/process-monitor/selftest.py · covers AC1 AC2 AC3 AC4 AC5 · the hook of 7bc5c93dee in the fixture, whose sleeping stubs run past the staged budget · none
New arm: tools/process-monitor/adopt-process-monitor.test.sh · covers AC1 · the hook of 7bc5c93dee beside a sleeping census, which returns at 90000 ms against at most 10000 · the arm's own bounds, from 10000 to 180000 ms down to 5000 to 10000

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-27 · initial draft.
- rev-2 · 2026-12-28 · §4 What is printed · folds `2026-12-27-build-TOOL-aSparedStart-3-deviation-3`: the printed
  seconds are cut down to one decimal by `renderSeconds`, never rounded up. No status, criterion label or criterion
  number moves.

## 9. Reuse audit

The seams are in the hook itself: `procmon-hook.js#runPython`, through which both children start, `runTether`, the
census branch of `main` that already reports a failure and stamps, and `writeStamp`. The suites extend
`HookFixture` and the adopter suite's hung-census arm. For the deadline itself no existing seam fits: each bound
this hook knows is a constant for one child, and `dispatch.js#readVerdict` bounds a pack from outside and tells it
nothing. The recall query returned TOOL-aMeasuredDrag-5, whose throttled path starts no process, and
TOOL-aReapedSpinner-5, whose S6 bounds the hook and rules out a background census. Neither compares the hook's
bounds with a pack budget, which came later.

Recall terms used: dispatcher pack hook budget-ms procmon throttle stamp census deadline spawnSync timeout PostToolUse SessionStart
