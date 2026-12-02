# KICK-aKeptRoute-3 — the incident's sequence as one fixture over the real engine and the real hook

**Status:** CLOSED · rev-3 · 2026-12-02 · node a · Tier-1 · base 7c685cecc · streams kickoff

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-KICK-aKeptRoute-1-agent-ledger.md](../build/2026-12-02-build-KICK-aKeptRoute-1-agent-ledger.md) | log | KICK-aKeptRoute-1 KICK-aKeptRoute-2 |
| [2026-12-02-build-KICK-aKeptRoute-3-1-acceptance-ledger.md](../build/2026-12-02-build-KICK-aKeptRoute-3-1-acceptance-ledger.md) | log | — |
| [2026-12-02-build-KICK-aKeptRoute-3-widen-5.md](../build/2026-12-02-build-KICK-aKeptRoute-3-widen-5.md) | widen | — |
| [2026-12-02-prompt-KICK-aKeptRoute-1-brief.md](../prompts/2026-12-02-prompt-KICK-aKeptRoute-1-brief.md) | research | KICK-aKeptRoute-1 KICK-aKeptRoute-2 |
| [2026-12-02-prompt-KICK-aKeptRoute-1-revision-3-brief.md](../prompts/2026-12-02-prompt-KICK-aKeptRoute-1-revision-3-brief.md) | research | KICK-aKeptRoute-1 KICK-aKeptRoute-2 |
| [2026-12-02-prompt-KICK-aKeptRoute-3-revision-brief.md](../prompts/2026-12-02-prompt-KICK-aKeptRoute-3-revision-brief.md) | research | — |
| [2026-12-02-review-KICK-aKeptRoute-1-diff-review-round1.md](../reviews/2026-12-02-review-KICK-aKeptRoute-1-diff-review-round1.md) | diff-review | KICK-aKeptRoute-1 KICK-aKeptRoute-2 |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-aTetheredBrood-51 cost a session its route four times across ordinary acts, and each cause now
has its own test. This unit replays the whole sequence once, over the real card engine and the real
`tools/hooks/scratch-guard.js`, so one route append is seen to carry a second rostered unit through
to a commit.

## 2. Scope (IN)

- **S1** — The plant `incident` in `skills/session-kickoff/card-store.fixture.sh`: §4's ten steps,
  each hook call a payload piped to the hooks kit's `scratch-guard.js` as this tree holds it, and
  three `held` lines. Observed by AC1 and AC2.
- **S2** — `run_card_hook`, the plant's one helper: a tool name and its command or target in, the
  hook's exit and stderr out, for session `t1` in the scratch repository. Observed by AC1.
- **S3** — `FLOOR_ASSERTIONS` in the kickoff suite rises by one, under a RAISED line naming this
  unit, and the fixture's header names the plant and what it does not check. The `manifest-check
  self-test` row of `tools/run-gates/selftest-budgets.txt` is re-priced by that file's own rule and
  stays at or under that leg's ceiling in `tools/gate-legs.json`, which is not edited. Observed by
  AC3 and AC5.
- **S4** — `help/orientation-card.md` says, under "With no item in flight", that a refused commit
  lists every card precondition it does not meet, each with its command. Observed by AC4.

## 3. Non-goals (OUT)

- No change to `skills/session-kickoff/manifest-check.sh` or to `tools/hooks/scratch-guard.js`. A
  step that fails is a finding for the unit that owns the code.
- The build index generator is not run. Step 9 writes the change a re-render leaves: a tracked file
  under the build's folder, modified and uncommitted.
- The spawn guard, a second session, and a remote other than the fixture's bare one.
- No suite run by the pass.

### Edges

- **consumes-from** `KICK-aKeptRoute-1` — the door: without it step 6's replay swaps the route for
  the published one
- **consumes-from** `KICK-aKeptRoute-2` — the list step 4 reads, and the sentence owed to
  `help/orientation-card.md`

## 4. Design

The plant reuses `write_card_fixture`, `run_card_append`, `write_card_records`, `run_card_replay`
and `run_card_engine`. The hook is found by the fixture's own `resolve_kit_file hooks
scratch-guard.js` over this tree, and run by `node` with `CLAUDE_PROJECT_DIR` and the payload's
`cwd` both the scratch toplevel as git spells it. No `node`, or no hook, is exit 2, the fixture
that could not be built. The hook finds the engine beside this fixture by its own tracked-file rung
(`tools/hooks/scratch-guard.js#resolveKickoffChecker`), so both sides are the tree's own code.

| # | Step | Checked |
|---|---|---|
| 1 | `ROUTED_PATHS="src/"` joins the conf and `src/a.txt` is committed; the kickoff appends a READY body routing `TOOL-tFix-1`, which publishes | none |
| 2 | the second unit is rostered: `write_card_records`, and the first unit's spec flipped to CLOSED, in one commit | none |
| 3 | the one route append: a route-only body naming both units | the route names two units |
| 4 | `--card --boundary` with no key planted, then the hook over `git commit -m x` | exit 2; stderr holds `Card preconditions`, an `item —` row naming `--card --boundary --build tFix`, and no `route —` row |
| 5 | the key `K1` planted, then `--card --pointers --session t1` | `item —` names `K1` |
| 6 | an untracked `src/new.txt`, a replay, the hook over a Write of `src/b.txt` | exit 0 |
| 7 | `src/a.txt` edited, a replay, the hook over an Edit of it | exit 0 |
| 8 | `src/new.txt` staged, `--card --lookup`, the hook over the Write | exit 0 |
| 9 | a tracked file under `memory/builds/tFix/` modified, a replay, the hook over the Write | exit 0 |
| 10 | the hook over `git commit -m x`; the commit made; `--card --boundary`; a replay; the hook over the Write | exit 0 twice |

After each of steps 3 and 5 to 10 the stored card and the card file both route two units. Only the
second unit is buildable from step 2 on, so a route that falls back to the published one unit is
refused by the write gate (`tools/hooks/scratch-guard.js#checkBuildable`).

The plant's steps are an `if` chain, not a `case`: AC2's sed range stops at the first line ending
`;;`, so a `case` arm inside the plant would cut the body it reads.

The three lines: `the commit at item none is refused once, listing item and its command`, `every
later hook call is admitted`, and `the stored card and the card file route two units after every
step`. At the base the first is MISSED for want of the list, and the other two at step 6.

In the scratch repository no policy file exists, so `actions.free` reads `read-only-probes`
(`tools/hooks/scratch-guard.js#checkFreeAction`), UNVERIFIED by a run. No role index exists, so the
role arm admits the main loop's write.

### Files touched (estimate)

- `skills/session-kickoff/card-store.fixture.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `help/orientation-card.md`
- `memory/builds/aKeptRoute/build/2026-12-02-build-KICK-aKeptRoute-3-1-acceptance-ledger.md`, the unit's
  acceptance ledger: a log record whose `**Evidences:** KICK-aKeptRoute-3` block answers every AC of
  this spec
- `memory/map/generated/symbols.json`, regenerated by `python tools/codebase-map/gen_map.py
  --write` and staged in the unit's commit
- `tools/run-gates/selftest-budgets.txt`, its `manifest-check self-test` row re-priced by that
  file's own rule

## 5. Acceptance criteria

- **AC1** — When `bash skills/session-kickoff/card-store.fixture.sh --plant incident` runs, it
  exits 0 and prints three lines, each ending `held`.
  Red when: a replay or a lookup swaps the route, so the hook refuses step 6's write.
  cost: 185 s wall, PINNED, the builder's one reading alone by direct CLI on node a 2026-12-02
  over base `fa24d9a7d`. The headroom under the suite loop's per-plant bound of 300 s is accepted:
  the plant stays one plant and the bound is not edited. A reading at or over the bound at the
  pass is a divergence, never a moved bound.
- **AC2** — When `sed -n '/^  incident)/,/;;$/p' skills/session-kickoff/card-store.fixture.sh | grep
  -c 'route-only'` is read beside the plant's body, one append after the kickoff carries a route.
  Red when: the plant re-appends the route after a step, which is the incident's workaround.
- **AC3** — When `grep -n -B3 '^FLOOR_ASSERTIONS=' skills/session-kickoff/manifest-check.test.sh`
  runs, the pin reads one above the pin it found, under a RAISED line naming `KICK-aKeptRoute-3`.
  Red when: the pin is unmoved.
- **AC4** — When `grep -c 'every card precondition' help/orientation-card.md` runs, it prints 1.
  Red when: the page still says a refusal names the value, the call and the build alone.
- **AC5** — When `git show --stat HEAD -- tools/run-gates/selftest-budgets.txt` runs, it names the
  file, and `grep -c 'KICK-aKeptRoute-3' tools/run-gates/selftest-budgets.txt` prints 1. When
  `awk -F'	' '$1 == "manifest-check self-test" { print $2 }' tools/run-gates/selftest-budgets.txt`
  runs, it prints a number at or under 6480, and `git diff --stat 7c685cecc -- tools/gate-legs.json`
  prints nothing.
  Red when: the `manifest-check self-test` row keeps a price that leaves the new plant out, the
  price passes the leg's ceiling, or the ceiling moved.
  figure: 6480 is DERIVED, the `ceiling` of that leg in `tools/gate-legs.json`.

## 6. Gates

`manifest-check self-test` · `scratch-guard self-test` · `leak shapes (every leftover ends within its bound)` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

New arm: skills/session-kickoff/manifest-check.test.sh · covers AC1 · the `incident` plant, run by the suite's loop over the fixture's list; staged RED by running it from a detached worktree of `7c685cecc` holding this unit's fixture file · `FLOOR_ASSERTIONS` raised by one from the pin as found

The kickoff suite is slow: it does not run in the pass, and runs at the close only on the owner's
typed opt-in.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft from brief `2026-12-02-prompt-KICK-aKeptRoute-1-brief`, item 4.
  Grounded at `7c685cecc`.
- rev-2 · 2026-12-02 · §4 Files touched · §6 · folded the three rulings of revision brief
  `2026-12-02-prompt-KICK-aKeptRoute-1-revision-3-brief`, the third build pass's divergence on two paths
  the commit hooks require, and its amended ruling 2. Files touched gains the unit's acceptance
  ledger and `memory/map/generated/symbols.json`. The leg line gains `recall floor` and
  `recall floor arms`, the two legs those paths' guards trip. No scope, design or AC moves.
- rev-3 · 2026-12-02 · §2 S3 · §4 · AC1 AC5 · folded the four rulings of revision brief
  `2026-12-02-prompt-KICK-aKeptRoute-3-revision-brief`, the first build pass's divergence on the
  budget row its plant moves. Files touched gains `tools/run-gates/selftest-budgets.txt`, S3 says
  the row is re-priced under the leg's ceiling, which is not touched, and AC5 observes it. AC1's
  cost is restated from the 185 s reading and the headroom under the per-plant bound is accepted.
  §4 says the plant's steps are an `if` chain. The leg line does not move: that file's guards
  trip no leg the checker joins.

## 9. Reuse audit

The seam is `skills/session-kickoff/card-store.fixture.sh`: its scratch repository, its stub
position engine and its helpers, with the payload shape of
`tools/hooks/actions-free.fixture.sh#run_fixture_call`. No existing seam fits a run of the real
hook over a card the real engine wrote: that fixture's own header says it checks neither.

Recall terms used: `python tools/memory-recall/query.py "which seam locks a node-local file two sessions write, and how does the orientation card keep its appended route across a replay" --terms "write_dir_lock_wait gov_feed_sh orientation card tail route re-key print_rekeyed_card write_card_parts lost update temp rename boundary append"`
