# TOOL-dMendedMail-13 — the pause row leaves every open state but `paused`

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 2 · advances TOOL-dPlacedRequest-110

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-13-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-13-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-13-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-13-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-13-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-13-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-13-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-13-4-builder.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

Build row B19 of `tools/loop/loop.toml` enters `paused` from `@open`, which holds `paused`, so gov's
counted graph has the cycle `paused -> paused` and only a stale pending row excuses it. This unit
writes B19's `from` out without `paused`, which removes the cycle. No shipped path uses the move it
removes.

## 2. Scope (IN)

- **S1** — In `tools/loop/loop.toml`, B19's `from` becomes
  `["planning", "designing", "building", "testing", "deploying", "parked"]`. Its other fields keep
  their bytes. Observed by AC1, AC2.
  **Readers:**
  by name: no code names the row. The docstring of `tools/runtime/lifecycle.py` names B19, and what it
  says stays true.
  by value: `tools/loop/loop_table.py#derive_from_states` is the one expansion of `from`. Behind it
  stand `tools/loop/loop_table.py#derive_move`, `tools/loop/loop_table.py#check_recorded_move` and
  `tools/loop/termination.py#derive_counted_graphs`. §4 "Who relies on a pause while paused" gives each
  caller's behaviour after the change.
- **S2** — The `# B19` comment above the row says why the states are written out, in the words §4 "The
  change" shows. Observed by AC4.

## 3. Non-goals (OUT)

- The row `cycle · paused -> paused · dWellOiledMachine` of `tools/loop/termination-pending.txt`.
  TOOL-dMendedMail-6 deletes it.
- T4 and T5, the two other `@open` rows. They enter terminals, so they close no cycle, and a paused
  build must stay closable.
- B20, the resume row, and what it does with a `prior` fact typed by hand.
- `tools/runtime/lifecycle.py`. It already answers a pause of a paused build without a move.
- A new word beside `@open`, or any change to `tools/loop/loop_table.py` or `tools/loop/termination.py`.
- `help/loop.md`, `help/runtime.md` and `tools/loop/README.md`. None states B19's `from`, and
  `help/runtime.md` already describes a pause of a paused build as it will stay.

### Edges

- **hands-off** `TOOL-dMendedMail-6` — the counted graph without the cycle, so that unit deletes the
  pending row without a `counted` finding taking its place

## 4. Design

### The change

```toml
# B19: every open state but paused, written out because `@open` holds paused. A pause of a paused build
# is no move: the runtime kit's lifecycle.py answers it `stay-paused` and starts a fresh wait.
[[transition]]
level = "build"
from = ["planning", "designing", "building", "testing", "deploying", "parked"]
item = "item.life.request"
outcome = "pause"
to = "paused"
witness = "the owner's request record"
```

The list is `[states]`'s `build` key (`tools/loop/loop.toml@e0f261ed:474`) less `paused`, in that key's
order. It is the seam rows E1 to E5 set: their comment writes the step states out because `@open` holds
`paused` and `parked` too (`tools/loop/loop.toml@e0f261ed:770`).

| Open state | In B19 | Why |
|---|---|---|
| `planning`, `designing`, `building`, `testing`, `deploying` | yes | the five step states, each pausable today |
| `parked` | yes | no record bars it, and B20 returns the build to `parked` through `prior` |
| `paused` | no | the state the row enters |

### Who relies on a pause while paused

Nothing does. The shipped command never asks for the move, and no test asserts it. A caller that asks
the table by hand gets a refusal, exit 1, where the base answered `paused → paused`, exit 0.

| Reader | On a pause while already paused | After the change |
|---|---|---|
| `tools/runtime/lifecycle.py#run_pause`, the owner's `pause` verb | reads the state first. On `paused` it answers the open `owner-write` item `stay-paused`, declares a fresh wait and returns before the hold and the move. | same: exit 0, no move asked, no refusal |
| `tools/runtime/lifecycle.py#wake_request`, the sweep applying a request on an unleased build | reaches `run_pause` through `apply_request`, so a second queued pause takes the same branch | same |
| `tools/runtime/lifecycle.py#run_resume` | takes `prior` from the newest move's `from`. A recorded `paused → paused` would make it resume into `paused`. | that record can no longer be written |
| `tools/runtime/waits.py#run_pause_ceiling` | offers `stay-paused` on the owner item and records no move | same |
| `tools/loop/loop_transition.py#write_transition`, the `record` verb run by hand | recorded a `paused → paused` transition | prints `refused — …: no row`, exits 1, writes nothing |
| `tools/loop/loop_table.py`, the `move` verb | answered `paused → paused`, exit 0 | prints the same refusal, exit 1 |
| `tools/loop/position.py#derive_position_into`, through `check_recorded_move` | accepted a recorded `paused → paused` | would refuse the build's position. None exists: no commit reachable from any ref carries a `Gov-Transition` trailer and `memory/builds/` holds no transition record, PINNED on 2026-12-23 at `e63f57de`. |
| `tools/loop/loop_table.py`'s self-test cases | pause from `building` and resume from `paused`, never a pause from `paused` | same |
| `tools/runtime/lifecycle_fixture.py`, case `pause-ceiling` | pauses two builds once each, never a paused one | same |
| `tools/loop/termination.py`'s plants | `dead-end` narrows each `@open` row; the others build on the real rows | T4 and T5 are still `@open`, so the plant still holds |
| `tools/unattended/unattended.sh` | `--hold` writes run state and asks for no loop move | same |
| `help/runtime.md`, "The pause ceiling" | says `pause` on a paused build answers `stay-paused` and starts a fresh wait | still true |
| `help/loop.md`, `tools/loop/README.md` | name a pause only as a lateral move and as what a resume undoes | still true |

`run_pause` reads the state from transition trailers alone, and reads `planning` where none is found.
Under a transition set without `trailer`, a second pause therefore asks for the move from `planning`,
before this unit and after it. This unit does not change that.

A deferred spec, `TOOL-dRankedPlan-4`, plans a disposal that applies B19 to a dormant build. It holds a
move the table refuses, and it gives an already applied record its own exit 0 line, so the narrowing
leaves its design standing.

### What was probed

The edit was applied in a scratch clone at `e63f57de` on 2026-12-23, and these readings are PINNED
there. The build table's counted graph held no cycle. The pause was admitted from the six listed states
and refused from `paused`. `tools/loop/loop_table.py#check_transition_tables` returned no refusal. The
termination plants `dead-end`, `stage-self-loop`, `stage-self-loop-drawn`, `stale-build`, `wait-stale`
and `empty-states` printed `held`. Rendering the reference pages and the codebase map changed no line.

### What this does not cover

- `python tools/loop/termination.py check` still prints the row's `stale:` line and exits 1. A row whose
  build has landed reads stale whatever the graph holds, so AC1 reads the graph itself.
- A repository stage's spliced state. `@open` expanded to it in the termination check, and the written
  list does not, as with E1 and E2. No pause is lost: the move engine does not read the spliced table
  (`tools/loop/splice.py`, "WHAT THIS DOES NOT CHECK"), so it already refuses that state as unknown.
- An open state added to `[states]` later. No check reports that B19 misses it, as none does for E1.

### Alternatives rejected

- **`@open` read as every open state but the row's own `to`.** It derives the list, but it changes the
  meaning of a shared word in `derive_from_states` for one row.
- **Keep the row and set a lateral self-move aside in `termination.py`.** The check would then pass an
  unbounded self-move for any row, not only this one.
- **A new self-test case for the refused move.** Once TOOL-dMendedMail-6 deletes the pending row, the
  `counted` rule reds on the cycle's return, so a second guard adds nothing.

### Files touched (estimate)

- `tools/loop/loop.toml`

## 5. Acceptance criteria

- **AC1** — When `python -c "import sys; sys.path.insert(0,'tools/loop'); import termination as t; c=t.read_termination_inputs('.'); print([t.render_cycle(x) for v in (None, c['gov']) for x in t.scan_cycles(t.derive_counted_graphs(c, v)[0])])"`
  runs from the repository root, it prints `[]`. At `e0f261ed` it prints
  `['paused -> paused', 'paused -> paused']`, once over the composition and once over gov, PINNED on
  2026-12-23.
  Red when: B19's `from` still holds `paused` or `@open`.
- **AC2** — When `for s in planning designing building testing deploying parked paused; do python tools/loop/loop_table.py move --level build --from $s --item item.life.request --outcome pause; echo "exit $?"; done`
  runs, each of the first six states prints a `move — build · <state> → paused` line and `exit 0`, and
  `paused` prints `refused — build · paused · item.life.request · pause: no row` and `exit 1`.
  Red when: an open state other than `paused` was dropped from the list, or `paused` was kept.
- **AC3** — When `python -c "import sys; sys.path.insert(0,'tools/runtime'); import lifecycle as l; did=[]; l.read_wait_seconds=lambda r:3600; l.read_build_state=lambda r,s:'paused'; l.write_owner_answer=lambda r,s,o:did.append(o); l.write_pause_wait=lambda r,q,s:did.append('wait') or 0; l.run_step=lambda *a,**k:did.append('step') or (0,''); print(l.run_pause('.',{'build':'fx','id':'r1','fleet-tag':'d'}),did)"`
  runs, it prints `0 ['stay-paused', 'wait']`: the owner's pause of a paused build succeeds and asks
  for no hold and no move.
  Red when: `run_pause` reaches the move on a paused build, so `step` joins the list and the verb would
  meet the new refusal.
- **AC4** — When `python tools/playbook/render_playbook.py --reference` and
  `python tools/codebase-map/gen_map.py --write` have run after the edit, `git diff --numstat -- help
  memory/map tools/loop` names `tools/loop/loop.toml` alone, and `grep -n -A8 '^# B19' tools/loop/loop.toml`
  prints the comment and the row as §4 "The change" gives them.
  Red when: a rendered view restates the row and went stale, or another file of the kit changed.

## 6. Gates

`loop definition` · `loop transition tables` · `loop termination` · `help reference pages` · `codebase-map coverage + freshness`

`loop termination` is a held suite. It runs on the owner's typed `slow suites:` line, else it is named
OWED, and its `check` stays red until TOOL-dMendedMail-6 deletes the stale rows. No arm is added or
moved. No gate checks a pause of an already paused build end to end; AC3 observes that branch in
process, with its reads and writes stubbed.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
