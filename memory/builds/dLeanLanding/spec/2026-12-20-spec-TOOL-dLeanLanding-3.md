# TOOL-dLeanLanding-3 — a manifest key `exclusive` runs a leg alone after the pool drains, so the rest of the bar runs at the node's width

**Status:** CLOSED · rev-3 · 2026-12-21 · node d · Tier-2 · base 8350e9ec · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLeanLanding-3-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLeanLanding-3-1-acceptance-ledger.md) | log | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-runlog-68acad84.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-runlog-68acad84.md) | log | TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-4 TOOL-dLeanLanding-5 |
| [2026-12-21-build-TOOL-dLeanLanding-3-deviation-3.md](../build/2026-12-21-build-TOOL-dLeanLanding-3-deviation-3.md) | deviation | — |
| [2026-12-21-build-TOOL-dLeanLanding-3-deviation-9.md](../build/2026-12-21-build-TOOL-dLeanLanding-3-deviation-9.md) | deviation | — |
| [2026-12-21-build-TOOL-dLeanLanding-3-reuse-scout.md](../build/2026-12-21-build-TOOL-dLeanLanding-3-reuse-scout.md) | research | — |
| [2026-12-21-build-TOOL-dLeanLanding-3-widen-4.md](../build/2026-12-21-build-TOOL-dLeanLanding-3-widen-4.md) | widen | — |
| [2026-12-20-prompt-TOOL-dLeanLanding-1-request.md](../prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-request.md) | research | TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-4 |
| [2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md) | research | TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-4 |
| [2026-12-21-prompt-TOOL-dLeanLanding-3-1-prompt-writer.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-3-1-prompt-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-3-2-reuse-scout.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-3-2-reuse-scout.md) | log | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-3-fold-2-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-3-fold-2-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-3-fold-2.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-3-fold-2.md) | research | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-3-fold-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-3-fold-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-3-fold.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-3-fold.md) | research | — |
| [2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md](../reviews/2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md) | diff-review | TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-4 |

<!-- /gen:spec-records -->

## 1. Goal

A leg whose manifest row carries `"exclusive": true` is started only when no other job of the bar
runs, after every other first attempt is dispatched, and nothing starts beside it. `leak shapes (every
leftover ends within its bound)` declares the key, so the bars on node `d` can drop `GATE_JOBS=1` and
run every other leg at the profile's width, while the one leg that needs a quiet node gets one. The
design is U3 of `memory/builds/aDietedBar/build/2026-12-20-build-TOOL-aDietedBar-2-landing-cost-design.md`,
which the owner approved on 2026-12-20.

## 2. Scope (IN)

- **S1** — The runner's manifest reader reads `exclusive`. A row carrying `true` sorts after every row
  that does not in the dispatch order, longest-first within each group, and rides a fifteenth row
  field the shell reads into a new `exclusives` array. Any other value is refused by name, exit 2,
  before a leg runs. Observed by AC1 and AC5.
- **S2** — The dispatch pass starts an exclusive leg only while no job runs, and starts nothing while
  one runs. The reader walks in manifest order as today and never hangs on an exclusive leg it reaches
  first, nor reports it as having no result. Observed by AC1, AC2 and AC3.
- **S3** — The tail release fires once every non-exclusive first attempt is dispatched, holds while an
  exclusive leg runs, and never releases an exclusive leg's own retry: that leg's retry is the serial
  retry after the drain, alone, as today. Observed by AC4.
- **S4** — The leg factory admits the key: `exclusive` joins `LEG_KEYS` in the runner canary and
  `KEY_ORDER` in `tools/run-gates/leg_factory.py`, whose `--conform` gains an `exclusive` arm refusing
  any value but `true` by name; `LEG_RENDERED_KEYS` in `tools/govkit/govkit.py` gains it. Observed by
  AC5 and AC6.
- **S5** — `leak shapes (every leftover ends within its bound)` declares `exclusive = true` on its
  `[[exempt_leg]]` row of `tools/govkit/registry.toml`, and `tools/gate-legs.json` is rendered from it.
  Observed by AC6.
- **S6** — The docs: the run-gates README's `Leg-row keys:` line and its key paragraphs, its retry
  section, and the "How the bar behaves" paragraph of `memory/guides/MERGE-BAR.md` state the key, where
  an exclusive leg runs, what "alone" does not cover, and that `GATE_JOBS=1` stays the rollback.
  Observed by AC7.

## 3. Non-goals (OUT)

- No change to `tools/run-gates/gate-profiles.txt`: the profile row for this node gives the width.
- No change to how `leak shapes` probes, nor to its own pool of shapes. `TOOL-aTetheredBrood-44` and
  `TOOL-aTetheredBrood-47` hold that pool, and `TOOL-aTetheredBrood-19` the reader's death on this node.
- No fence against another bar, another session's processes, or anything else on the node outside
  this bar's own pool. "Alone" means alone in this bar.
- The deployer's emitter does not carry the key into an adopter's manifest, and `LEG_KEY_FLOORS` gains
  no row. No `[[gate_leg]]` of any descriptor declares it, and the one row that does is gov's own
  `[[exempt_leg]]`, which never travels. A later descriptor that needs it adds the floor row then.
- `exclusive` does not join `DECLARATIVE_LEG_KEYS` in `tools/run-gates/held_halves.py`. Like `ceiling`, it
  changes how a leg is executed, so the row hash keeps it, and `leak shapes` re-earns its reuse once.
- No kit version constant moves: the lander mints each kit's bump (`tools/push-main.sh`, its "KIT
  VERSIONS ARE MINTED HERE" comment).
- No edit under `tools/roles/`, `tools/playbook/` or `tools/gate-lint/`, which dGradedGrowth holds.

### Edges

none

## 4. Design

### What the pool does today

The manifest reader, a Python program inside `tools/run-gates/run-gates.sh`, sorts every row by its
prior seconds, longest first, and prints that order as line 1 (`order = sorted(...)` in the program
that sets `legs`). The shell reads it into `ORDER`, then `disp=($ORDER)`. The reader loop walks `WALK`,
the manifest grouped by chunk, and on each pass dispatches from `disp` while `live` counts fewer than
`JOBS` running jobs, then reports the walk's `next` leg once its `.rc` exists, else blocks on `wait -n`
(the loop below `live` in `tools/run-gates/run-gates.sh`). When nothing runs and legs remain
undispatched it forces one dispatch, so the loop always moves. That comment records how an
undispatched leg was once reported dead. Once `di` reaches `ndisp`, `run_tail_retry` starts one
deferred leg's retry while at most one other job runs. After the loop and the final `wait`,
`run_leg_retry` runs every deferred leg once more, each alone (`tools/run-gates/run-gates.sh#run_leg_retry`).

### The key, read once

In the manifest program, before `order` is computed:

```python
for l in data:
    if "exclusive" in l and l["exclusive"] is not True:
        sys.stderr.write("run-gates: leg %r declares exclusive %r: the key is true or absent\n"
                         % (l.get("name"), l["exclusive"]))
        sys.exit(3)
order = sorted(range(len(data)), key=lambda i: (data[i].get("exclusive") is True, -prior[i]))
```

Exit 3 already reaches `run-gates: cannot parse <manifest>` and exit 2, so the refusal names the leg
and its value on stderr and no leg runs. `false` is refused too: absence is the one way to say no.
Each row gains a fifteenth field after the key specs, `1` for an exclusive row and empty otherwise. The
row reader's `read -r` gains `ex_` after `ks_`, so `ks_` stops at its own field, and
`exclusives+=("${ex_:-}")`. The header's `dispatch` key records `ORDER`, so it shows the exclusive legs
last.

### The dispatch pass

After `disp=($ORDER)`, `EXCL_FROM` is the first position in `disp` whose leg is exclusive, or `ndisp`
where none is. The sort puts every exclusive leg at or after it. The pass's condition becomes:

```bash
while [ "$di" -lt "$ndisp" ] && { live; nlive=$LIVE_N; [ "$nlive" -lt "$JOBS" ]; } \
      && { [ "$di" -lt "$EXCL_FROM" ] || [ "$nlive" = 0 ]; }; do
```

Below `EXCL_FROM` nothing changes. At or past it, a leg starts only while `live` counts no job, and the
next pass sees that leg running and starts nothing. A guard-skipped or held exclusive leg already holds
its `.rc` and is passed over as today, once the pool is idle. With no exclusive leg, `EXCL_FROM` is
`ndisp` and the condition is today's.

**The reader cannot hang on an exclusive leg it reaches first.** While its `.rc` is missing and jobs
run, the reader blocks on `wait -n`, which returns as each job ends. When the last one ends, `live`
counts none, so the next pass starts the exclusive leg. Where nothing runs and the pass started
nothing, the forced dispatch below it fires with `LIVE_N` at 0, so it may start an exclusive leg too.
The `(no result)` fallback is reached only with `di` at `ndisp`, and an exclusive leg is dispatched
before `di` gets there.

### The tail release and the retries

The release is called at `[ "$di" -lt "$EXCL_FROM" ] || run_tail_retry` instead of at `ndisp`, so it
still runs in the drain of the ordinary legs. In `run_tail_retry` two builtin tests are added before
it counts jobs. It skips a `.defer` marker whose leg is exclusive. It returns at once while any
exclusive leg at positions `EXCL_FROM` to `di - 1` of `disp` has no `.rc`, so no retry starts beside
one. No retry precedes an exclusive leg either: tail retries are pool jobs, which `live` counts, and an
exclusive leg starts only at zero. Within one pass of the loop the dispatch pass runs before the
release, so when the pool empties the exclusive leg wins.

An exclusive leg keeps its own ceiling and its first attempt's deferral. Its `GATE retry` line reads
`beside 0 neighbours`. Its retry is never released in the tail and is always `run_leg_retry`'s, after
the final `wait` and alone. `run_leg_retry`, the reuse sample and the same-tree re-run keep their
places after the loop, so each runs after every exclusive leg has ended.

### What else runs while the pool drains for it

| Part | While the pool drains for an exclusive leg, and while it runs |
|---|---|
| `chunk_close` | unchanged: a chunk closes when the walk leaves it. A chunk holding an exclusive leg closes after that leg reports, so later chunks' lines print later with the same bytes. The chunk's seconds in `CHUNK_ROLLUP` include the wait; they go to the durable records only. |
| the wall | unchanged: `arm_wall` is armed at the first dispatch and covers the drain and the exclusive legs. A breach kills an exclusive leg as any other. |
| the memory pause | never holds an exclusive leg: `check_dispatch_pause` lets a dispatch go when nothing runs (`tools/run-gates/run-gates.sh#check_dispatch_pause`). |
| the census | unchanged: sampling continues, and the exclusive leg's `.leg` row carries its `foreign` field, which says whether another bar ran beside it. |
| the timing record | unchanged: the leg's seconds are measured alone and recorded as today. They still feed the prior, which no longer places an exclusive leg. |
| `GATE_JOBS=1` | every leg runs one at a time as today, the exclusive legs last. It stays the rollback. |

### What "alone" does not cover

Another bar on the node, which the turnstile admits by its own slots; another session's processes;
and the leg's own pool of shapes. The census `foreign` field reports the first, and nothing here
reports the other two.

### The leg factory and its readers

| Reader | Change |
|---|---|
| `LEG_KEYS` in `tools/run-gates/run-gates.test.sh` | gains `exclusive`, with the two-half probe every key since `signature` carries: a row with `exclusive` passes, the near-miss `exclusiv` reds |
| `KEY_ORDER` in `tools/run-gates/leg_factory.py` | gains `exclusive` after `ceiling`, which fixes where the rendered row writes it |
| `tools/run-gates/leg_factory.py#check_declarations` | an `exclusive` arm on both sides, as the `ceiling` arm reads them: `leg {nm!r} declares exclusive {v!r} in {side} of {file}: the key is true or absent` |
| `LEG_RENDERED_KEYS` in `tools/govkit/govkit.py` | gains `exclusive`, so `govkit selftest`'s catalog join, which reds a `KEY_ORDER` or `LEG_KEYS` member the table does not declare, stays green |
| the runner | the refusal in "The key, read once" |

`render_rows` takes an `[[exempt_leg]]` row's keys that are members of `LEG_KEYS`
(`tools/run-gates/leg_factory.py#render_rows`), so the registry row renders the key once `LEG_KEYS`
holds it. An adopter's manifest carries no `exclusive`, so its fifteenth field is empty and it runs as
today.

### Inventory

| Minted | Kind | Graded by |
|---|---|---|
| `exclusive` | leg-row key | `LEG_KEYS`, `KEY_ORDER`, `LEG_RENDERED_KEYS` |
| `exclusives`, `EXCL_FROM`, `ex_` | shell variables | none declared |
| `measure_ex_overlaps` | shell function in the suite | the lexicon's `sh.function` cell |

The runner mints no function. The suite mints one fixture helper, `measure_ex_overlaps`
(`tools/run-gates/run-gates.test.sh#measure_ex_overlaps`), so the codebase map moves with this unit.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh` — the reader's refusal and sort, the fifteenth field, `EXCL_FROM`,
  the dispatch condition, the release's call site, `run_tail_retry`'s two tests and comments.
- `tools/run-gates/run-gates.test.sh` — `LEG_KEYS`, the key's two-half probe, the fixture arms of §7,
  and `FLOOR_ASSERTIONS`.
- `tools/run-gates/leg_factory.py` — `KEY_ORDER`, the `exclusive` arm, and its selftest case.
- `tools/run-gates/README.md` — the `Leg-row keys:` line, the key's paragraph, and the retry section.
- `tools/govkit/govkit.py` — `LEG_RENDERED_KEYS`.
- `tools/govkit/registry.toml` — `exclusive = true` on the `leak shapes` exempt row.
- `tools/gate-legs.json` — rendered by `python tools/run-gates/leg_factory.py --write`.
- `memory/guides/MERGE-BAR.md` — the "How the bar behaves" paragraph. It has no template: no kit
  descriptor names it (`git grep -n guides/MERGE-BAR -- 'tools/**/kit.toml'` prints nothing).
- `memory/guides/SESSION-KICKOFF.md` — the `last-audit` re-stamp of its manifest-audit block, whose
  watch list names `tools/run-gates/run-gates.sh` and `tools/gate-legs.json`: the pre-commit hook
  refuses a commit touching either without it.
- `memory/map/generated/symbols.json` — re-rendered by the codebase-map kit's `gen_map.py --write`,
  because the suite's new function leaves it stale to `gen_map.py --check`.
- `memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-3-1-acceptance-ledger.md` — the
  unit's acceptance ledger.

This unit and `TOOL-dLeanLanding-2` both write `tools/run-gates/run-gates.sh`, its suite, its README,
the `last-audit` stamp of `memory/guides/SESSION-KICKOFF.md` and `memory/map/generated/symbols.json`.
The two are of different orders, so they never run at once. `TOOL-dLeanLanding-4` shares one file with
this unit, the generated `memory/map/generated/symbols.json`: each pass renders it from its own tree,
and the main loop re-renders it when the passes merge.

### Alternatives rejected

- (a) Weight a leg by slots, so `leak shapes` takes all of them, as `TOOL-aReapedSpinner-23` proposed
  for a leg that spawns a nested bar. Rejected: it starts the leg as soon as enough slots free up,
  which can be first or in the middle of the bar, and a held slot count is a second scheduler. The
  owner approved the drain-then-alone form.
- (b) Run the exclusive legs before the pool starts. Rejected: the reader walks in manifest order, so
  every chunk before the leg's own waits on it either way, and the first leg verdict comes later.
- (c) Keep the tail release at `ndisp`. Rejected in §8 F1.

## 5. Production-readiness checklist

- security — no new write path: the runner reads one more manifest key, and the leg factory and the
  canary grade it. A malformed value refuses rather than runs.
- perf / scale — the bar runs at the profile's width again, with each exclusive leg serial at the end.
  The design models the close at 847 seconds after U3 against 1963 today (DERIVED, the design record's
  section 5, U3), and this build's own close measures it.
- error / empty / loading states — no exclusive leg: `EXCL_FROM` is `ndisp` and the pool is today's. A
  manifest whose every leg is exclusive runs them one at a time. A malformed value: exit 2, named.
- observability — the header's `dispatch` key shows the exclusive legs last; their `GATE retry` lines
  read `beside 0 neighbours`; the `.leg` row's `foreign` field shows another bar beside one.
- risks — legs slow down two to three times in a crowd, and a leg near its ceiling can time out; the
  runner already retries such a leg alone. The serial tail adds the exclusive legs' own seconds after
  the drain.
- testing — the fixture arms of §7, each also observed by its own direct check.
- migration — none: an adopter's manifest without the key runs as today. Node `d` stops exporting
  `GATE_JOBS=1` by hand once this lands; nothing in the tree sets it.
- user docs — the run-gates README and `memory/guides/MERGE-BAR.md`. No page under `help/` describes
  the bar: the docs leg's list holds `entry:run-gates` as seeded in
  `memory/project/docs-undocumented.txt`, and `git grep -l GATE_JOBS -- help` prints nothing.

## 6. Acceptance criteria

The fixture is a scratch repository holding a copy of the run-gates kit and a manifest named by
`GATE_LEGS`, run with `GATE_TURNSTILE=0` and `GATE_FULL=1`. Its legs are `bash -c` sleepers that append
`EPOCHREALTIME` to `start` and `end` files named after the leg, and one of them, first in manifest
order, carries `"exclusive": true`.

- **AC1** — When the runner runs the fixture at `GATE_JOBS=4` with four ordinary legs and the
  exclusive one, the exclusive leg's interval overlaps no other leg's interval, at least two ordinary
  legs overlap each other, and the run record header's `dispatch` key lists the exclusive leg's index
  last.
  Red when: the exclusive leg starts beside a running leg, or the others run one at a time.
- **AC2** — When the same fixture run ends, every leg's `GATE ok` line prints in manifest order, the
  exclusive leg's first, no line reads `(no result)`, and the runner exits 0.
  Red when: the reader hangs on an exclusive leg it reaches first, or reports it before it ran.
- **AC3** — When the same fixture runs at `GATE_JOBS=1`, it exits 0 with every leg's `GATE ok` line,
  and no two intervals overlap.
  Red when: the rollback changes a verdict or refuses the key.
- **AC4** — When an ordinary leg with a ceiling of `1` sleeps past it on its first attempt and passes on
  its retry, beside an exclusive leg that does the same, the ordinary leg's `.retry` interval overlaps
  no exclusive interval; the exclusive leg's `.retry.leg` row starts after every other attempt's end,
  the first attempts and the ordinary leg's tail retry alike; and its `GATE retry` line reads
  `beside 0 neighbours`. Every bound is read from the start and end fields of the run record's `.leg`
  rows, in nanoseconds, each asserted an integer of nineteen digits before any is compared, never from
  the fixture's `EPOCHREALTIME` files.
  Red when: a tail retry starts beside an exclusive leg, or an exclusive leg's retry runs in the tail.
- **AC5** — When the fixture's exclusive row carries `"exclusive": "yes"`, the runner exits 2, its
  stderr names the leg and `'yes'`, and no `start` file exists; the same holds for `false`. When
  `python -c` loads `tools/run-gates/leg_factory.py` and calls `check_declarations` on one declaration
  whose row carries `exclusive = "yes"`, it returns one finding whose arm is `exclusive`.
  Red when: a malformed value runs, or runs the leg concurrently.
- **AC6** — When `python tools/run-gates/leg_factory.py --check` runs, it exits 0; a `python -c` over
  `tools/gate-legs.json` prints exactly one row carrying `exclusive`, `leak shapes (every leftover ends
  within its bound)`, with the value `true`; the `LEG_KEYS=` line of the runner canary beside the runner
  holds the word `exclusive` once, and `'exclusive' in govkit.LEG_RENDERED_KEYS.split()` prints `True`.
  Red when: the key is declared and not rendered, or rendered and not admitted.
- **AC7** — When `git grep -n exclusive -- tools/run-gates/README.md memory/guides/MERGE-BAR.md`
  runs, its output includes the `Leg-row keys:` line, the key's paragraph naming what "alone" does not
  cover, and the MERGE-BAR paragraph naming `GATE_JOBS=1` as the rollback.
  Red when: a doc still says every leg shares the pool.
  cost: AC1 to AC4 drive the real runner over a fixture whose legs sleep for seconds each.

## 7. Gates

`run-gates canary` · `run-gates gov canary` · `run-gates evidence` · `run-gates turnstile` · `run-gates run-log line` · `gate-leg conformance` · `leg-factory selftest` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `adopt instructions selftest` · `policy fixtures` · `measure-legs selftest` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

`govkit refusal join`, `govkit acceptance matrix`, `adopt instructions selftest`, `policy fixtures`,
`measure-legs selftest`, `recall floor` and `recall floor arms` are owed because their guards name a
file this unit edits.
`run-gates canary` and `leg-factory selftest` hold the new arms; both are slow suites, run only on the
owner's typed opt-in, and each new arm is observed RED by its criterion's direct check at the base,
where the key is ignored and the exclusive leg runs in the crowd.

New arm: tools/run-gates/run-gates.test.sh · covers AC1 AC2 AC3 AC4 AC5 · the dispatch condition without the exclusive clause, the release called at `ndisp` with no hold, and the reader's check removed; red on the base, where the key is ignored · its `FLOOR_ASSERTIONS` rises by the assertions added
New arm: tools/run-gates/leg_factory.py · covers AC5 · a declaration carrying `exclusive = "yes"`, and one carrying `false`; red on the base, where the arm does not exist · none

## 8. Open questions

- **F1** — Where may the tail release fire once a bar holds an exclusive leg?
  (a) Once every non-exclusive first attempt is dispatched, held while an exclusive leg runs, never
  releasing an exclusive leg's own retry: the release keeps its use in the drain of the ordinary legs,
  and no retry overlaps an exclusive leg. (b) At `ndisp`, as today: no retry overlaps either, but with
  the exclusive legs last in `disp` the release then waits for the last one to start, so the ordinary
  legs' tail retries lose the drain they were built for (`TOOL-aSparedSpawn-3`). (c) Never in a bar
  holding an exclusive leg: simplest, and loses the same. Recommendation: (a).
  RESOLVED (agent, 2026-12-20, delegated): (a), the release at `EXCL_FROM` with the exclusive hold.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft from the brief
  `2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief`, grounded at `8350e9ec`.
- rev-2 · 2026-12-21 · §4 · folds `2026-12-21-build-TOOL-dLeanLanding-3-deviation-3`: Files touched
  names the kickoff guide's `last-audit` re-stamp and the codebase map's re-render, and the inventory
  names the suite's one new function.
- rev-3 · 2026-12-21 · §6 · folds `2026-12-21-build-TOOL-dLeanLanding-3-deviation-9`: AC4 bounds the
  exclusive leg's retry by every other attempt's end, the ordinary leg's tail retry included, read from
  the `.leg` rows' nanosecond fields.

## 10. Reuse audit

No reuse scout record names a unit of dLeanLanding yet, so the `reuse-first` probe here is this
writer's own read of the house index, `python tools/codebase-map/house_index.py` at index `a2240f0e`:
no shared library under `tools/lib/` schedules a pool or orders a dispatch. The seam this unit extends
is the runner's own dispatch pass and tail release in `tools/run-gates/run-gates.sh`, its manifest
program's `order`, and the leg factory's per-key arms in `tools/run-gates/leg_factory.py#check_declarations`.
The recall query returned `TOOL-aTetheredBrood-44`, `-47` and `-19`, which hold the leg's own pool and
reader and are out of scope (§3); `TOOL-aSparedSpawn-3`, the tail release this unit holds; and
`TOOL-aReapedSpinner-23`, whose slot-weight idea §4 rejects.

Recall terms used, through `python tools/memory-recall/query.py "run one gate leg alone after the pool drains, and judge the close's cheap Definition of Done items before the merge bar" --terms "leak shapes GATE_JOBS contention serial retry pool width turnstile exclusive gates-green definition of done held ask auto-file newest unit warn attribution"`:
leak shapes GATE_JOBS contention serial retry pool width turnstile exclusive gates-green definition of done held ask auto-file newest unit warn attribution
