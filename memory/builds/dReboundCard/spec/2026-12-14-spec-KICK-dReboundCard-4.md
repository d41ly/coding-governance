# KICK-dReboundCard-4 — the item boundary's own bound, sized from a recorded measurement, and a skip line naming what the read runs

**Status:** CLOSED · rev-3 · 2026-12-19 · node d · Tier-2 · base 8eb20618 · streams kickoff · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-KICK-dReboundCard-4-1-acceptance-ledger.md](../build/2026-12-14-build-KICK-dReboundCard-4-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-KICK-dReboundCard-4-boundary-measurement.md](../build/2026-12-14-build-KICK-dReboundCard-4-boundary-measurement.md) | research | — |
| [2026-12-14-build-KICK-dReboundCard-4-deviation-7.md](../build/2026-12-14-build-KICK-dReboundCard-4-deviation-7.md) | deviation | — |
| [2026-12-14-build-KICK-dReboundCard-4-deviation-8.md](../build/2026-12-14-build-KICK-dReboundCard-4-deviation-8.md) | deviation | — |
| [2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md](../build/2026-12-19-build-KICK-dReboundCard-1-runlog-325e112e.md) | log | KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-5 |
| [2026-12-14-prompt-KICK-dReboundCard-1-brief.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-brief.md) | research | KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 |
| [2026-12-14-prompt-KICK-dReboundCard-1-spec-brief.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-1-spec-brief.md) | research | KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 |
| [2026-12-14-prompt-KICK-dReboundCard-4-1-prompt-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-4-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-4-2-spec-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-4-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-4-3-prompt-writer.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-4-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-KICK-dReboundCard-4-4-builder.md](../prompts/2026-12-14-prompt-KICK-dReboundCard-4-4-builder.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-4-1-spec-writer.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-4-1-spec-writer.md) | log | — |
| [2026-12-19-prompt-KICK-dReboundCard-4-fold.md](../prompts/2026-12-19-prompt-KICK-dReboundCard-4-fold.md) | research | — |
| [2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1.md) | diff-review | KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 |

<!-- /gen:spec-records -->

## 1. Goal

The item boundary's position read answers on node d instead of being killed at a bound sized for
another read. It gets its own bound, sized from a recorded measurement of its cost, and a skip line
that names the bound and what the read runs, so a skip is honest about why. This is item 3 of the
brief and acceptance A4.

## 2. Scope (IN)

- **S1** — `CARD_BOUNDARY_BOUND`, a new bound in seconds in `skills/session-kickoff/manifest-check.sh`,
  defaulting to 60, its env override the fixture's, declared beside `CARD_POSITION_BOUND` with a
  comment naming the measurement record. Observed by AC1 and AC5.
- **S2** — `run_item_boundary` runs `position.py <slug> --boundary <pointer>` under
  `CARD_BOUNDARY_BOUND`. `CARD_POSITION_BOUND` keeps its 10 s default, PINNED 2026-11-21, and bounds
  the replay's `position —` cell alone, untouched. Observed by AC1 and AC5.
- **S3** — The skip reason `run_item_boundary` writes on a kill names the bound's value and
  variable and that the read runs the unattended driver's `--plan`, as §4 "The skip line" spells
  it. Observed by AC2.
- **S4** — The measurement record
  `memory/builds/dReboundCard/build/2026-12-14-build-KICK-dReboundCard-4-boundary-measurement.md`,
  serving `research KICK-dReboundCard-4`: the BASE figures with their commands, and the tip's, as §4
  "The record" states. Observed by AC3 and AC4.
- **S5** — The docs: the comments above the two bounds and above `run_item_boundary`, and in
  `help/orientation-card.md` the "When the section is rewritten" paragraph names the bound, its
  default and what a skip prints. Observed by AC5.
- **S6** — No ask is filed: the row TOOL-dReboundCard-1 in `memory/builds/dReboundCard/BACKLOG.md`,
  filed 2026-12-14, already asks the owner of `tools/unattended/` for the cost of the driver's
  `--plan`, most of the read. Its text now ends by naming the record of S4,
  `2026-12-14-build-KICK-dReboundCard-4-boundary-measurement`. Observed by AC6.
- **S7** — One new plant in `skills/session-kickoff/card-store.fixture.sh`, which the suite runs, the
  `New arm:` line of §7. NOT OBSERVED by a criterion of §6 as a suite arm; AC1 and AC2 run the plant
  directly as a fixture.

## 3. Non-goals (OUT)

- Speeding the unattended driver's `--plan`, or `position.py`'s `read_handover`: the ask S6
  names, TOOL-dReboundCard-1.
- No edit of `tools/unattended/`, `tools/loop/` or `tools/hooks/scratch-guard.js`, each owned
  elsewhere.
- The replay's `position —` cell and its bound, `CARD_POSITION_BOUND`, keep their bytes and value.
- No change to when the boundary verb starts, which the scratch guard decides, or to its detached
  start.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### What the boundary reads today

`run_item_boundary` (`skills/session-kickoff/manifest-check.sh#run_item_boundary`) resolves the loop
kit's `position.py` and runs `timeout -k 2 "$CARD_POSITION_BOUND" "$py" "$pos" "$1" --boundary "$2"`
(`skills/session-kickoff/manifest-check.sh@3863d647:3062`). On exit 124 or 137 it writes the reason
`the position read did not answer within <n>s`
(`skills/session-kickoff/manifest-check.sh@3863d647:3067`), which `run_card_boundary` prints as
`boundary — skipped: <reason>` and `render_pointers` writes as the `forks — skipped:` and
`item — skipped:` lines (`skills/session-kickoff/manifest-check.sh#render_pointers`).

`CARD_POSITION_BOUND` defaults to 10, PINNED 2026-11-21 above the 7.3 s measured over dKeptSession
(`skills/session-kickoff/manifest-check.sh@3863d647:304-308`). It bounds two reads: this one, and the
replay's `position.py <slug> --json` for the `position —` cell
(`skills/session-kickoff/manifest-check.sh@3863d647:3416`).

`run_item_boundary` has three callers: `run_card_boundary`, the `--card --boundary` verb;
`write_pointers`, through `write_card_pointers` for `--card --pointers --session` and the verb's
crossing; and `write_build_card`, for every publish and follow
(`skills/session-kickoff/manifest-check.sh@3863d647:2893`). The scratch guard starts the verb
detached and reads its lines at the next shell call (`tools/hooks/scratch-guard.js#checkItemBoundary`),
so no session waits on it.

### What the orientation measured

On node d at BASE `8eb20618`, measured 2026-12-14 and PINNED by the spec brief
`2026-12-14-prompt-KICK-dReboundCard-1-spec-brief`:

| Read | Wall |
|---|---|
| `position.py <slug> --boundary <pointer>`, four runs | 16.0, 20.0, 20.0 and 24.6 s |
| `position.py <slug> --json` | 17.0 s |
| the same under cProfile | 16.3 s, 12.6 s of it `read_handover` |
| `unattended.sh --plan <slug>` alone | 14.1 s |
| `unattended.sh --version` | 0.5 s |

`read_handover` runs the driver's `--plan` whenever `GOV_POSITION_STATES` is unset
(`tools/loop/position.py#read_handover`). So every boundary read on node d overran the
10 s bound, PINNED 2026-11-21, and the next shell call printed the skip line.

### The bound

`CARD_BOUNDARY_BOUND=${CARD_BOUNDARY_BOUND:-60}` sits directly below `CARD_POSITION_BOUND`. Its
comment says it is PINNED 2026-12-14 from the record of S4, about 2.4 times the slowest measured
read, 24.6 s, and that its env override exists for the card-store fixture's slow-stub plant and is
not an adopter knob, as its siblings' comments say. The comment above `CARD_POSITION_BOUND` drops
the item boundary and keeps the replay's read.

`run_item_boundary`'s `timeout` reads `CARD_BOUNDARY_BOUND`, and so do its reason line and the
comment above it (`skills/session-kickoff/manifest-check.sh@3863d647:3051`). All three callers take
the new bound, since each runs the same read.

### The skip line

On exit 124 or 137 the reason is

```
the position read did not answer within <n>s (CARD_BOUNDARY_BOUND); it runs the unattended driver's --plan
```

with `<n>` the bound's value, so the verb prints `boundary — skipped: ` and that reason. The reason
is about 100 bytes, DERIVED from the fenced line above with a two-digit `<n>`, against BASE's 45,
and the pointers section carries it twice, on its `forks —` and `item —` lines. The section is already bounded by the door's cap, and a section past it is not
written (`print_card_unwritten`).

### The record

`memory/builds/dReboundCard/build/2026-12-14-build-KICK-dReboundCard-4-boundary-measurement.md`
opens with `**Serves:** research KICK-dReboundCard-4`. It names the node and its host, and each
figure with the command that took it, under three headings:

- `## At BASE 8eb20618`: the table above, with its source, the spec brief, and the verb's skip line
  as BASE printed it;
- `## At the tip`: three runs of `time python tools/loop/position.py dReboundCard --boundary none`,
  the read the bound now covers, and one of `time bash skills/session-kickoff/manifest-check.sh
  --card --boundary --build dReboundCard --session <sid>` in the run's worktree, with its first line;
- `## What this does not measure`: another node, a build with more units, and a warm or cold disk
  cache told apart.

### What this does not check

- That 60 s, PINNED 2026-12-14 from the record of S4, fits another node or a larger build: the
  record is node d's, at one build's size.
- A follow under the loop kit's own 120 s bound, tools/loop/loop_transition.py@074dc48b:1298, on its
  `--card --follow` run: the boundary read inside a follow can now take
  up to 62 s, DERIVED as the bound plus `run_item_boundary`'s kill grace, where it took 12. A follow
  past that bound prints the loop kit's `card — skipped:` line, and the move stands, as that
  function's docstring says.
- The replay's `position —` cell, which still skips past its 10 s bound, PINNED 2026-11-21, on
  node d.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `CARD_BOUNDARY_BOUND` | shell constant | ungraded: the lexicon declares no `sh.constant` cell |
| `pointers-bound` | card-store fixture plant | ungraded: a plant name is a `case` label |

### Files touched (estimate)

- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/card-store.fixture.sh`
- `help/orientation-card.md`
- `memory/builds/dReboundCard/build/2026-12-14-build-KICK-dReboundCard-4-boundary-measurement.md`
- `memory/builds/dReboundCard/BACKLOG.md`, the row TOOL-dReboundCard-1 that S6 rewords
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp alone, since its `watch:` line names
  `skills/session-kickoff/manifest-check.sh`
- what `gen_build_index.py --write` re-renders from the pass's measurement and deviation records, owed
  in the same commit: the record count and records table of `memory/builds/dReboundCard/README.md`,
  this spec's generated records block, the dReboundCard row of `memory/LIVE.md`, and the
  deviation-record count of the dClosedLoop as-built view,
  `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md`

### Alternatives rejected

- Raising `CARD_POSITION_BOUND` to 60. The replay's `position —` cell is read while a resumed session
  waits on its hook, and the brief keeps that cell and its bound out of scope.
- Making the read answer inside the 10 s bound, PINNED 2026-11-21. The cost is the driver's
  `--plan`, in `tools/unattended/`, which a sibling session owns; TOOL-dReboundCard-1
  asks its owner.
- Handing the read a `GOV_POSITION_STATES` the checker derives. The checker would run the driver's
  `--plan` itself and pay the same cost, plus a second reader of its output (`[one-fact]`).

## 5. Production-readiness checklist

- security — no new write path or surface: a bound and a message.
- perf / scale — the detached verb can now run up to 62 s, DERIVED as its bound plus the kill
  grace, where it was killed at 12. No session waits on it. A synchronous `--card --pointers`, publish or follow
  waits up to that long for its boundary read on a node as slow as node d.
- error / empty / loading states — a read past the bound prints the new reason; a read that answers
  prints the boundary's lines as today.
- observability — the skip line names the bound's value and variable and the `--plan` it runs; the
  record holds the figures.
- risks — the follow's 120 s bound in the loop kit, tools/loop/loop_transition.py@074dc48b:1298,
  §4 "What this does not check".
- testing — one new plant in `skills/session-kickoff/card-store.fixture.sh`, which the suite runs;
  AC1 and AC2 run it as a fixture, and AC3 runs the verb on node d.
- migration — none.
- user docs — `help/orientation-card.md`.

## 6. Acceptance criteria

`CS` is `bash skills/session-kickoff/card-store.fixture.sh --plant pointers-bound`, a fixture that
builds its own scratch repository and stub position engine, run from the repository root at the
unit's commit. Its plant runs `--card --boundary` twice over a stub sleeping 3 s, a PINNED literal
of the plant: once with `CARD_POSITION_BOUND=1` and `CARD_BOUNDARY_BOUND=10`, once with
`CARD_BOUNDARY_BOUND=1`.

- **AC1** — When `CS` runs, it exits 0 and prints a `held` line saying the first run printed
  `boundary — none → ` and the planted key, with no `MISSED` line.
  Red when: `run_item_boundary` still reads `CARD_POSITION_BOUND`, so the first run prints
  `boundary — skipped: the position read did not answer within 1s`, its bound the plant's PINNED 1.
  cost: one plant, a scratch repository and bare remote, a minute or two.
- **AC2** — When `CS` runs, it prints a `held` line saying the second run printed
  `boundary — skipped: the position read did not answer within 1s (CARD_BOUNDARY_BOUND); it runs the unattended driver's --plan`, its bound the plant's PINNED 1.
  Red when: the reason names no variable or no `--plan`, as BASE's does.
- **AC3** — When `time bash skills/session-kickoff/manifest-check.sh --card --boundary --build
  dReboundCard --session <sid>` runs in the run's worktree on node d, `<sid>` the session whose card
  file there names its owner, its first line opens `boundary — ` and is not a `boundary — skipped:`
  line naming a bound.
  Red when: the read is still killed, which printed
  `boundary — skipped: the position read did not answer within 10s` at BASE 8eb20618.
  figure: the wall time is DERIVED at observation and written into the record as the tip's figure.
  permission: the verb rewrites that session card's `## pointers` section, as the scratch guard's
  detached start already does at every commit.
  cost: up to 62 s, DERIVED as `CARD_BOUNDARY_BOUND` plus the `timeout -k 2` kill grace.
- **AC4** — When `git ls-files -- memory/builds/dReboundCard/build/` runs, it lists a record whose
  name ends `-boundary-measurement.md`. Over that record, `grep -c '^## At BASE 8eb20618$'` and
  `grep -c '^## At the tip$'` each print 1, `grep -c '24.6'` prints at least 1, and `grep -c --
  '--card --boundary --build dReboundCard'` prints at least 1; its first lines hold `**Serves:**
  research KICK-dReboundCard-4`.
  Red when: the record holds only one side, or the tip's side names no run of the verb.
- **AC5** — When `git grep -n 'CARD_BOUNDARY_BOUND' -- skills/session-kickoff/manifest-check.sh
  help/orientation-card.md` runs, each file prints at least one line, and the script's lines include
  the declaration and the `timeout` inside `run_item_boundary`; and `git grep -n
  'CARD_POSITION_BOUND' -- skills/session-kickoff/manifest-check.sh` prints no line inside
  `run_item_boundary`, and prints the replay's `--json` read.
  Red when: the bound is not split, or the replay's read moves to the new bound.
- **AC6** — When `git grep -n -- '--plan' -- memory/builds/dReboundCard/BACKLOG.md` runs, it prints
  a row naming `unattended.sh` and the record's stem
  `2026-12-14-build-KICK-dReboundCard-4-boundary-measurement`.
  Red when: the driver's cost is left unasked.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `manifest-check self-test` · `scratch-guard self-test` · `kickoff-manifest ratchet` · `docs` · `recall floor` · `recall floor arms` · `chain-packet self-test`

`manifest-check self-test` runs the new plant with every other plant `card-store.fixture.sh --list`
names. It is a slow suite, run only on the owner's typed `slow suites:` opt-in, and warned owed
without it; the plant is observed red and green by AC1 and AC2 run directly. `scratch-guard
self-test` is the other suite whose guard names `skills/session-kickoff/`, held alike.
`kickoff-manifest ratchet` grades the re-stamped manifest. `docs` grades the page. `recall floor` and
`recall floor arms` are the legs whose guards name `memory/`. `chain-packet self-test` is the leg whose
guard the re-rendered as-built view trips.

New arm: skills/session-kickoff/manifest-check.test.sh · covers AC1 AC2 · the card-store.fixture.sh plant `pointers-bound`, which the suite runs from that fixture's `--list`: a stub sleeping 3 s, a PINNED literal of the plant, answers under `CARD_POSITION_BOUND=1` with `CARD_BOUNDARY_BOUND=10`, and skips naming the variable and `--plan` under `CARD_BOUNDARY_BOUND=1`; red with `run_item_boundary`'s `timeout` reading `CARD_POSITION_BOUND` · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the spec brief
  `2026-12-14-prompt-KICK-dReboundCard-1-spec-brief`, unit 4, and the prompt record
  `2026-12-14-prompt-KICK-dReboundCard-1-brief`, acceptance A4, grounded at `8eb20618`.
- rev-2 · 2026-12-14 · §2 §4 §5 §6 §7 · S2 AC1 AC2 AC3 · each figure the work order lists as
  having no pin now carries PINNED, DERIVED, an id or a path:line citation on its own line; the
  design is unchanged. From the work order
  `2026-12-14-prompt-KICK-dReboundCard-4-2-spec-writer`.
- rev-3 · 2026-12-19 · §2 S6 · §3 · §4 · §7 · folds `2026-12-14-build-KICK-dReboundCard-4-deviation-7`
  (editorial): no ask is filed, and the existing row TOOL-dReboundCard-1 names the measurement
  record; and `2026-12-14-build-KICK-dReboundCard-4-deviation-8` (editorial): Files touched lists the
  generated index re-renders the pass commit carries, and §7 the leg whose guard the as-built view
  trips. No status, label or number moves.

## 10. Reuse audit

The seams this unit extends: `skills/session-kickoff/manifest-check.sh#run_item_boundary`, the one
bounded boundary read every caller shares, which takes its own bound; the declared-bound block of
the same script, where each sibling bound carries its pin and its env override; and the card-store
fixture's stub position engine with its planted `delay`, which the `position-skips` plant already
uses to pass a lowered bound. `python tools/codebase-map/reuse_lookup.py "item boundary position read
bound timeout skip line"` ranked generic `read`, `skip` and `read_policy_value` names in other kits,
none of them a card bound; no existing seam fits beyond the read's own function.
Recall terms used: item boundary position read bound timeout skip line.
