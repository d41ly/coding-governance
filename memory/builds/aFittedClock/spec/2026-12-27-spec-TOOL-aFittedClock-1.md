# TOOL-aFittedClock-1 — a dispatcher entry gets the time its own event needs, and an update applies it

**Status:** CLOSED · rev-2 · 2026-12-27 · node a · Tier-2 · base 444ea8d9 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aFittedClock-1-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-aFittedClock-1-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-aFittedClock-1-deviation-1.md](../build/2026-12-27-build-TOOL-aFittedClock-1-deviation-1.md) | deviation | — |
| [2026-12-27-build-TOOL-aFittedClock-1-deviation-2.md](../build/2026-12-27-build-TOOL-aFittedClock-1-deviation-2.md) | deviation | — |
| [2026-12-27-build-TOOL-aFittedClock-1-red-fix-1.md](../build/2026-12-27-build-TOOL-aFittedClock-1-red-fix-1.md) | red-fix | — |
| [2026-12-27-build-TOOL-aFittedClock-1-red-fix-3.md](../build/2026-12-27-build-TOOL-aFittedClock-1-red-fix-3.md) | red-fix | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-fix.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fix.md) | research | DEPL-aFittedClock-3 |
| [2026-12-27-prompt-DEPL-aFittedClock-3-fold.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold.md) | research | PLAY-aFittedClock-2 DEPL-aFittedClock-3 |
| [2026-12-27-prompt-TOOL-aFittedClock-1-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aFittedClock-1-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aFittedClock-1-2-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aFittedClock-1-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aFittedClock-1-3-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aFittedClock-1-3-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aFittedClock-1-4-builder.md](../prompts/2026-12-27-prompt-TOOL-aFittedClock-1-4-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-aFittedClock-1-5-builder.md](../prompts/2026-12-27-prompt-TOOL-aFittedClock-1-5-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-aFittedClock-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md) | research | PLAY-aFittedClock-2 DEPL-aFittedClock-3 |
| [2026-12-27-review-DEPL-aFittedClock-3-diff-review-round1.md](../reviews/2026-12-27-review-DEPL-aFittedClock-3-diff-review-round1.md) | diff-review | PLAY-aFittedClock-2 DEPL-aFittedClock-3 |

<!-- /gen:spec-records -->

## 1. Goal

A dispatcher entry's `timeout` is written against its own event's default, so no hook is cut off before
its packs' budgets run out. An `update` that lands a new `settings-merge.py` renders the wired entries
again, so an adopter receives the correction without wiring anything by hand.

## 2. Scope (IN)

- **S1** — `tools/settings-merge.py#render_dispatch_entries` compares the entry's time, the sum of its
  packs' budgets in seconds rounded up plus 10, with the default of that event. It writes `timeout`
  only where the time is greater. The defaults are two module constants (§4 Data model). Observed by AC1.
- **S2** — `tools/govkit/govkit.py#run_fragment_merges` adds the wired fragments to its merge where the
  target's `settings-merge.py` is in `landed`. A wired fragment is a receipt row whose file exists and
  whose fragment name has a row in `.claude/hook-packs.json`. That row must also hold no `fragment` key,
  as an older vintage wrote it, or one equal to the receipt row's path, so an adopter's own pack under a
  name gov also ships stays out. A fragment with no row stays unwired, and a kit in `skip` stays out. It
  prints one line saying how many joined. This covers the join alone; §4 states what a later `apply`
  does. Observed by AC2 and AC3.
- **S3** — The `update` verb stops putting an untouched kit into `_fr_skip`. That set becomes the inert
  kits, the held kits and the kits the receipt does not claim. Without this S2 does nothing in the case
  it exists for (§4 Evidence). Observed by AC2.
- **S4** — Under `GOVKIT_RERENDER=0`, an `update` that landed `settings-merge.py` prints one line saying
  that the wired entries were not rendered again. Observed by AC4.
- **S5** — This repository's `.claude/settings.json` is rendered again by the new `settings-merge.py`.
  Observed by AC5.
- **S6** — The three places that state one default for every event state the per-event rule instead: the
  comment in `render_dispatch_entries`, the comment of selftest arm 7d in `tools/settings-merge.py`, and
  the paragraph "The hook entry's timeout" in `help/runtime.md`. That paragraph also says that an
  `update` landing `settings-merge.py` renders the wired entries again. Observed by AC6.

## 3. Non-goals (OUT)

- No change to a pack's budget, to the time added for the dispatcher, or to which packs are wired.
- No clamp and no warning for `SessionEnd`. The harness raises that budget only up to its own ceiling,
  60 s (PINNED 2026-12-27, from the brief), so an entry above it is still cut. No pack of this repository
  runs on that event.
- No repair for a target that took the new `settings-merge.py` under `GOVKIT_RERENDER=0`. S4 tells the
  operator, and one `settings-merge.py --fragment` call over any wired fragment renders every entry.
- No version bump. The lander mints it (`tools/govkit/govkit.py#cmd_epoch`).
- The renormalize guard belongs to `DEPL-aFittedClock-3`. S2 makes `update` write
  `.claude/settings.json` on more runs, and that unit's design already covers the file as the run's own
  write. No criterion of either unit rests on the other, so no edge is declared.

### Edges

none

## 4. Design

### Evidence

A scratch gov holding the runtime and settings-merge kits, and a target installed from it, were driven
with copies of the engines at the base and the change prototyped over them. The target had one wired
`UserPromptSubmit` pack of `budget-ms` 35000 and one fragment its owner had unwired. The next gov commit
changed `settings-merge.py` alone. The results below are PINNED 2026-12-27.

| Engine under `update --write` | `UserPromptSubmit` timeout | Unwired fragment |
|---|---|---|
| base | none | unwired |
| S1 and S2, without S3 | none | unwired |
| S1, S2 and S3 | 45 | unwired |

The second row is the trap. `_fr_skip` holds every kit outside `touched_kits`, and a run that lands only
`settings-merge.py` touches only the settings-merge kit, so every wired fragment is skipped.

### Data model

Two constants sit above `render_dispatch_entries`. The values are those the brief read on the hooks page
of the Claude Code docs, section Timeouts (PINNED 2026-12-27), and the comment beside them names that
page and date.

```python
_HOOK_DEFAULT_SECONDS = 600
_EVENT_DEFAULT_SECONDS = {"UserPromptSubmit": 30, "Interrupt": 30, "PreModelSwitch": 30,
                          "PostModelSwitch": 30, "MessageDisplay": 10, "SessionEnd": 1.5}
```

The test becomes `budget > _EVENT_DEFAULT_SECONDS.get(ev, _HOOK_DEFAULT_SECONDS)`. The written value stays
`budget`, a whole number. An entry whose time equals its default carries no `timeout`.

### The join in `run_fragment_merges`

1. Resolve `sm`, the receipt's `settings-merge.py` row, before the early return on an empty `frags`.
2. Move `table`, `read_pack_rows` and `read_frag_name` up beside it. They keep their bodies.
3. Where `sm` is in `landed` and `settings-merge` is not in `skip`, add each `.fragment.json` receipt row
   that is not already in `frags`, whose kit is not in `skip`, whose file exists and whose
   `read_frag_name` is a key of `read_pack_rows()`. The pack row under that key must hold no `fragment`
   key, or one equal to the receipt row's path. Keep `frags` sorted.
4. Where any joined, print
   `govkit <verb> — hooks: <sm> landed, so <n> wired fragment(s) are rendered again`.
5. The rest of the function is unchanged. A joined fragment has a row before the merge, so it never
   enters `added`, and a rollback never unwires it.

`apply` passes every receipt path as `landed`, so nothing is left to join there. The rollback call in
`write_kit_restore` passes fragment paths only, so `sm` is never in its `landed`.

The test on the `fragment` key covers this join alone. A fragment in `landed` is merged whatever its pack
row records, so a later `apply` still replaces an adopter's pack of the same name with gov's, as at the
base.

One merge call carries every fragment, as today. A joined fragment that `settings-merge.py` refuses
therefore refuses the whole call, and the existing `REFUSED by settings-merge` lines name each one.

### The caller in `update`

`_fr_skip` starts as `read_inert_kits(deploy)` plus the receipt kits outside `claimed`, where it named
those outside `touched_kits`. A path in `_fr_landed` belongs to a touched kit or to an unclaimed one, so
no landed fragment changes its answer. The comment above the `gained` branch says that later runs wire
only what they land; it gains the exception for a landed `settings-merge.py`.

The S4 line is printed in the existing `GOVKIT_RERENDER=0` branch:
`govkit update — hooks: <sm> landed and the wired entries were NOT rendered again — GOVKIT_RERENDER=0 is exported`.

### Rollout

Render `.claude/settings.json` with one `python tools/settings-merge.py --fragment <wired fragment>`
call, never by hand, since one call renders every event. Here `UserPromptSubmit` gains a `timeout` and
`PreToolUse`, `SessionStart`, `Stop` and `PreCompact` lose theirs, because the default is longer. The
foreign `PostToolUse` entry keeps its own. `.claude/hook-packs.json` does not move.

### Files touched (estimate)

- `tools/settings-merge.py`
- `tools/govkit/govkit.py`
- `tools/govkit/selftest.py`
- `help/runtime.md`
- `.claude/settings.json`
- `memory/map/generated/symbols.json`, as `gen_map.py --write` renders it. The pre-commit hook refuses a
  commit whose symbol file does not list the new functions and constants.

### Bug classes

- `filter-term-no-fixture-reaches` — a direct call of `run_fragment_merges` with an empty skip set passes
  without S3, so only an arm that runs the `update` verb sees that term of the filter.

### Alternatives rejected

- Render on every `update`. It would rewrite an adopter's settings on runs that changed nothing there.
- Write `timeout` on every entry. It needs no table, but it shortens every event whose default is longer.

## 5. Production-readiness checklist

- security — no new surface. The merge runs the target's own `settings-merge.py`, as it does today, and an
  owner's unwire stays unwired. The join leaves an adopter's own pack as it is; a later `apply` does not.
- perf / scale — at most one extra merge call per `update`, and one `--resolve-fragment` call per joined
  fragment, only on a run that lands `settings-merge.py`.
- error / empty / loading states — an absent or unreadable pack table joins nothing, since
  `read_pack_rows` answers empty. A receipt row whose fragment file is gone joins nothing.
- observability — the lines of S2 and S4.
- risks — the defaults are the harness's and can change. The comment beside the table names the page and
  the date, and no gate compares them with the live page.
- testing — the arms in §7.
- migration — none by hand. The first `update` that lands this `settings-merge.py` renders the entries,
  because the `govkit.py` that runs is gov's own. After a revert the entries keep their longer times
  until the next merge renders them, which cuts nothing.
- user docs — `help/runtime.md`, S6.

## 6. Acceptance criteria

- **AC1** — When `render_dispatch_entries` is called from `python -c` over a table of one event, packs of
  20000 and 15000 `budget-ms` give `timeout` 45 on `UserPromptSubmit` and none on `PreToolUse`. A pack of
  1000 gives 11 on `SessionEnd`. On `PreToolUse`, 600000 gives 610, 300000 with 400000 gives 710, and
  590000 gives none.
  Red when: one default is applied to every event, which gives no `timeout` on `UserPromptSubmit`.
  figure: DERIVED, each is the sum in seconds plus 10.
- **AC2** — When `govkit.py update --write` runs over a scratch target and the only gov change is
  `settings-merge.py`, the wired `UserPromptSubmit` entry goes from no `timeout` to 45, the output holds
  `1 wired fragment(s) are rendered again`, and the fragment the owner unwired has no row in
  `.claude/hook-packs.json`. The run exits 0.
  Red when: the fragment's untouched kit is still in `_fr_skip`, or the join ignores the pack table.
  fixture: a scratch gov with a runtime and a settings-merge entry; the base `settings-merge.py` is the
  first vintage.
- **AC3** — When `run_fragment_merges` is called with `landed` holding only the `settings-merge.py` path
  and `skip` holding the wired fragment's kit, it returns `{}` and `.claude/settings.json` keeps its
  bytes. With `skip` empty and one more receipt row naming a fragment file that does not exist, the
  wired entry is still rendered.
  Red when: the join does not read `skip`, or a missing file reaches the merge and refuses it.
- **AC4** — When the `update` of AC2 runs with `GOVKIT_RERENDER=0` exported, it prints
  `the wired entries were NOT rendered again` and `.claude/settings.json` keeps its bytes.
  Red when: the branch names only landed fragments and says nothing.
- **AC5** — When `python tools/settings-merge.py --check --fragment tools/runtime/stop-guard.fragment.json`
  runs in this repository, it exits 0. In `.claude/settings.json` the only dispatcher entry with a
  `timeout` is `UserPromptSubmit`, and its value is 40.
  Red when: the file still holds the render of the base, which has four other timeouts and not this one.
  figure: DERIVED from the `UserPromptSubmit` rows of `.claude/hook-packs.json`, their sum plus 10.
- **AC6** — When `git grep -nE "60 s, UNVERIFIED|the 60 s default" -- tools help` runs, it prints
  nothing, and the "The hook entry's timeout" paragraph of `help/runtime.md` names the default of
  `_HOOK_DEFAULT_SECONDS`, the six events with their own and the render on `update`.
  Red when: one of the three places of S6 keeps the old default.

## 7. Gates

`settings-merge selftest` · `govkit selftest` · `govkit selfcheck` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `policy fixtures` · `check-wiring self-test` · `lexicon naming predicates` · `playbook parity`

The self-tests run only on the owner's typed opt-in. Each new arm is observed RED over 444ea8d9 and then
GREEN by a direct run of that arm.

New arm: `tools/settings-merge.py` · covers AC1 · arm 7f beside 7e in `check_render_arms`; one default for every event reds the 45 · none
New arm: `tools/govkit/selftest.py` · covers AC3 · in `check_fragment_wiring`; the base joins nothing, so the entry with an empty skip set does not move, and a join by name alone replaces an adopter's own pack · none
New arm: `tools/govkit/selftest.py` · covers AC2 AC4 · a new function over a scratch gov of two entries, run after `check_fragment_wiring`; restoring `touched_kits` in `_fr_skip` reds AC2 · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-27 · initial draft.
- rev-2 · 2026-12-27 · §2 S2 · §4 The join, Files touched · §5 · §7 · folds
  `2026-12-27-build-TOOL-aFittedClock-1-deviation-1` and `2026-12-27-build-TOOL-aFittedClock-1-deviation-2`,
  as built at `e4c2a55daa`. §7 names `recall floor`, which the symbol file trips.

## 10. Reuse audit

- No reuse scout record exists for this unit. The seams extended are `render_dispatch_entries`,
  `run_fragment_merges` with its two nested readers, and the `_fr_skip` set of `update`. For the
  per-event defaults no existing seam fits: `git grep -lE "PreModelSwitch|MessageDisplay"` over `tools`,
  `help`, `.claude` and `skills` printed nothing at the base. The records that built the present rule are
  TOOL-dWellOiledMachine-45 S8, TOOL-dWellOiledMachine-79 S45 and TOOL-aRoutedQuill-5 S4.
- Recall terms used: `settings-merge timeout budget-ms dispatcher hook-packs render_dispatch_entries
  run_fragment_merges fragment landed unwired UserPromptSubmit harness default`
