# TOOL-aLeanOrder-1 — the spec writer's order says it is complete, what a spec's form is, and its call budget

**Status:** CLOSED · rev-1 · 2026-12-27 · node a · Tier-2 · base b8985a24 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aLeanOrder-1-replay-sheet.md](../build/2026-12-26-build-TOOL-aLeanOrder-1-replay-sheet.md) | research | — |
| [2026-12-26-build-TOOL-aLeanOrder-1-trial-protocol.md](../build/2026-12-26-build-TOOL-aLeanOrder-1-trial-protocol.md) | research | — |
| [2026-12-27-build-TOOL-aLeanOrder-1-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-aLeanOrder-1-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-aLeanOrder-1-reuse-scout.md](../build/2026-12-27-build-TOOL-aLeanOrder-1-reuse-scout.md) | research | — |
| [2026-12-27-build-TOOL-aLeanOrder-1-trial-instruments.md](../build/2026-12-27-build-TOOL-aLeanOrder-1-trial-instruments.md) | research | — |
| [2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md](../build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md) | research | — |
| [2026-12-27-build-TOOL-aLeanOrder-1-widen-1.md](../build/2026-12-27-build-TOOL-aLeanOrder-1-widen-1.md) | widen | — |
| [2026-12-26-prompt-TOOL-aLeanOrder-1-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aLeanOrder-1-2-orienter.md](../prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-2-orienter.md) | log | — |
| [2026-12-26-prompt-TOOL-aLeanOrder-1-3-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-3-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aLeanOrder-1-4-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-4-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aLeanOrder-1-5-builder.md](../prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-5-builder.md) | log | — |
| [2026-12-26-prompt-TOOL-aLeanOrder-1-5-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-5-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md](../prompts/2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md) | research | — |
| [2026-12-27-prompt-TOOL-aLeanOrder-1-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aLeanOrder-1-2-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-2-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aLeanOrder-1-3-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-3-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aLeanOrder-1-4-reuse-scout.md](../prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-4-reuse-scout.md) | log | — |
| [2026-12-27-prompt-TOOL-aLeanOrder-1-5-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-5-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aLeanOrder-1-6-builder.md](../prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-6-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-aLeanOrder-1-7-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aLeanOrder-1-7-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

`handoff.py` adds three tested texts to the work order of a `gov-spec-writer` that is handed one
unit whose spec is still an unfilled scaffold. In the trial that order gave specs of equal grade for
fewer calls and less output on every held-out task, and here the session has nothing to remember.

## 2. Scope (IN)

- **S1** — `render_handoff` places three texts in the order when the condition of §4 holds: the
  opening, `### closing the pass` and `### your budget`. Observed by AC1.
- **S2** — the texts are the tested ones, with only the changes §4 lists: the header line, the leg
  command of the Gates line, the fork record of the Open questions line, and the owed command in the
  return's `summary`. Observed by AC2.
- **S3** — an order the condition does not cover keeps the `## Task` section it has today, byte for
  byte. Observed by AC3.
- **S4** — `frame` and `--framed-by` render the same task, and the copy of the order a prompt writer
  reads under `input:work-order` carries the texts too. Observed by AC4.
- **S5** — a suite arm fills a real scaffold by the form lines of the rendered order alone and runs
  the four checks over it, and check 12 again at a terminal status, which is where it reads a fork
  record. So the lines cannot drift from `memory/TEMPLATE-SPEC.md` unseen.
  Observed by AC5.
- **S6** — the role file hands the decision over to an order that says it is complete, and its
  rendered agent file and role index follow. Observed by AC6.
- **S7** — the kit's README and the help page say when the texts appear, and that the dispatcher runs
  the command in `summary` and sends red lines back to the same agent. Observed by AC7.
- **S8** — the main loop replays the order the new code prints, on the two held-out tasks, before the
  build closes. Observed by AC8.

## 3. Non-goals (OUT)

- The builder's order. Its lean form did not beat the unlanded form of aStraightErrand on both unseen
  tasks, and its close needs that build's `close_pass.py`.
- Agents inside a `Workflow`. The trial did not replay them.
- The effort level. Medium effort was not run on the unseen tasks.
- Cutting the role file's slices. No shorter role file was tried.
- A shorter order in place of the prompt writer's framing. A card raised the spec writer's calls.
- A text for a FOLD task, a repair of a written spec, a batch or an item's work order.
- Any edit to `SKILL.template.md`, which branch/aProppedDoor is rewriting.
- A program that runs the owed checks for the dispatcher. The command in `summary` is enough here.

### Edges

- **hands-off** external — the builder's lean order, to be taken up once aStraightErrand's
  `close_pass.py` has landed

## 4. Design

### The condition

A new helper `render_scaffold_texts(root, memory_root, slug, role, unit, item)` in `handoff.py`
returns the opening paragraph and the two blocks, or nothing. It returns them when all of these hold:

1. `role` is `gov-spec-writer`.
2. `unit` names one unit. A batch passes None for it (`tools/roles/handoff.py#render_handoff`).
3. `item` is None.
4. `resolve_unit_spec` finds the unit's spec, and that file is an unfilled scaffold.
5. `check-spec-tokens.py` is a file in the directory that holds the kit, `KIT_DIR.parent`.

A spec is an unfilled scaffold when a line outside every fence holds the fill marker, the slot opener
that `tools/memory-tree/gen_build_index.py#FILL_MARKER` names. The walk is
`tools/roles/roles_lib.py#read_unfenced_lines`. Hygiene check 12 skips fenced lines as well, so a
finished spec that shows the marker in a fence reads as finished to both. An unfenced mention cannot
stand in a finished spec, because check 12 refuses it.

`resolve_unit_spec` raises where two files define the unit. The helper catches that and returns
nothing, since the order renders today and must go on doing so.

Point 5 keeps the texts out of an install that lacks the checker. The texts name its commands, and
that install's role file already lists the checks to run by hand.

### Where each text goes

Both routes and the prompt writer's copy pass through `render_handoff`, so there is one call.

| Text | Place | Why there |
|---|---|---|
| the opening | the first paragraph of `opening`, a blank line, then today's first line | the first words of the order inside its level-6 envelope |
| `### closing the pass` | slot `contract`, added after the row contract and before `### return-schema` | where the trial put it |
| `### your budget` | slot `return`, which no order without an item fills | last, where the trial put it |

The two headings get their rows in `FRAME_BLOCK_SLOTS`. The blocks are authored `(slot, text, None)`
tuples, as `render_policy_blocks` gives, so the fence and anchor checks grade them.
`derive_block_extents` reads `opening` as the string it is handed, so a longer one stays measured.

`print_framed_spawn` needs no change.

### The texts

They are module constants beside `RETURN_SCHEMA_LEAD`, where the kit keeps its other fixed order
texts. The template holds only slots, and a unit of `instructions.toml` reaches an order only through
feature tags, which nothing supplies yet (`tools/roles/handoff.py#NO_FEATURES`).

The source to copy is `memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-instruments.md`.
The opening is the first paragraph under `## Task` of its section "The lean builder order, on b5".
The two blocks are the fenced blocks of "What the lean spec writer's order adds, on s4".
Copy them as they stand, with these changes and no others:

- The unit id in the return object is the order's unit.
- A new line stands first in the list: `- **Header**: the status OPEN becomes SPECCED, and nothing
  else on that line changes.`
- The first sentence of the Gates line becomes: one line of backticked leg names and `·`, holding
  every leg that `python <checker> --legs-for <each file touched>` prints without the word `broad`.
- The Open questions line becomes: `none`, or the one shape below, with the options ranked most
  feature-rich first and the pick the first of them.
- The value of `summary` in the return object becomes: `<two sentences> Owed by the dispatcher:
  python <checker> --run-checks <spec path>. Send red lines back to this same agent.`

The shape of a resolved fork, on one line of the text:

```text
- **F1** — <question> (a) <option>. (b) <option>. RESOLVED (agent, <date>, delegated): (a) — <why>. options: (a) > (b) · pick: (a) · admitted-by: principle.p18
```

The text departs from the tested one in the fork line because the tested line was wrong. It left out
the fork record that `memory/TEMPLATE-SPEC.md` asks of every fork an agent resolves. The planning
verb grades such a spec FORKED, and `--dispatch` then holds its unit. By the main loop's count, five
of the eight specs the lean order gave at high effort grade FORKED for this, and none of today's
order. PINNED 2026-12-27. The four checks missed it, since check 12 reads the record only at a
terminal status. The header line is new because the scaffold says OPEN, and today's writers return a
spec that is SPECCED.

`<checker>` is `lib.render_script_path(root, KIT_DIR.parent / "check-spec-tokens.py")` and
`<spec path>` is the path `resolve_unit_spec` gave, so both commands run as printed from the
repository root. `<each file touched>` stays as written, for the agent to fill.

The marker is spelled once in `handoff.py`, as a constant the test reads. The text has to name it to
the agent in any case. The arm of S5 takes its scaffold from the real writer, so a marker that moves
in `gen_build_index.py` leaves the order without its texts and reds that arm.

### The role file

`tools/roles/agents/gov-spec-writer.agent.md` gains one sentence after the paragraph that ends
"follow it.":

> Where the work order says it is complete, it decides which steps, checks and reading are owed, and
> what you return.

The bullet on the four gates closes with: "Where the work order says it is complete, its dispatcher
runs them after you return." The role is level 5 and the order level 6, so without the sentence the
role would win.

The role's `budget` rises by the bytes the two additions add to the static block, in the same commit,
because the growth rule of `check_roles.py` reds a role that is over budget and has grown.
Then `render_agents.py --write` renders `.claude/agents/gov-spec-writer.md` and `.claude/roles.json`.

### What the dispatcher does

The agent returns `done` with the owed command in `summary`. The dispatcher runs the command. Where
it exits other than 0, the dispatcher sends the red lines to the same agent and runs it again after
the fix. The author keeps its context, and in the trial it mended a fault in fewer calls than a new
agent did.

If the dispatcher forgets, the commit hook's hygiene check still refuses a spec that breaks the form.
It does not run the guard-leg join or the pinned-facts check, so those two wait for the bar.

### Bug classes

- `consumer-armed-against-a-stub-of-its-producer`
- `fixture-passes-by-finding-nothing`
- `two-answers-to-one-question`
- `a-suite-types-a-count-the-tree-grows`

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/agents/gov-spec-writer.agent.md`
- `tools/roles/render_agents.py`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/README.md`
- `help/roles.md`
- `.claude/agents/gov-spec-writer.md`
- `.claude/roles.json`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

The suite file grows, so its row in `memory/project/shell-role.txt` takes a widen record. The map is
rendered, never edited. aStraightErrand also edits `README.md`, `render_agents.py`, `help/roles.md`
and the suite, so each addition is one block at the end of its section.

## 5. Production-readiness checklist

- security — N/A. The texts are fixed, and the two values put into them are a unit id already held to
  its grammar and paths the kit derives.
- perf / scale — one read of one spec file per render of a `gov-spec-writer` order with a unit.
- error / empty / loading states — no spec, two specs or no checker gives today's order, never a
  refusal.
- observability — the texts stand in the written prompt file, inside the bytes the task-sha covers.
- risks — a dispatcher may skip the owed command. The commit hook then catches the form alone.
- testing — one new suite arm and one new case, both in §7.
- migration — additive. An adopter's update brings the kit files, and `render_agents.py --write`
  renders the agent file, as after any role change.
- user docs — `help/roles.md`, step 5 of the hand-over, and the framing part of the kit's README.

## 6. Acceptance criteria

The probes below run in a scratch clone where `gov_record.py new spec` has written a real scaffold for
a unit of a build that has none.

- **AC1** — When `python tools/roles/handoff.py render --role gov-spec-writer --build <slug> --unit <id> --stdout`
  runs over the scaffold, the level-6 part of `## Task` opens with the "This order is complete"
  paragraph, `### closing the pass` stands before `### return-schema`, and `### your budget` is the
  last block.
  Red when: a heading loses its row in `FRAME_BLOCK_SLOTS`, or the helper is not called.
- **AC2** — When a `python -c` probe compares that output with the instruments record, every line of
  the opening and of the two blocks is in the order, except the unit id, the first sentence of the
  Gates line, the Open questions line and the `summary` value. The order adds the Header line and no
  other, and both commands name files that exist.
  Red when: one tested line is reworded or left out, or a change §4 does not list is made.
- **AC3** — When the kit at base `b8985a24` and the changed kit each render the same order, the two
  `## Task` sections are equal for each of these: a finished spec, a finished spec showing the marker
  in a fence, `--item item.design.unit-spec`, `gov-builder` on the scaffold, a build with two specs of
  the unit, and a kit with no `check-spec-tokens.py` beside it.
  Red when: any one condition of §4 is dropped from the helper.
- **AC4** — When a `python -c` probe calls `run_frame_routes` for `gov-spec-writer` over a scaffold,
  the two `## Task` sections are equal and hold all three texts, and the prompt writer's `--for` order
  holds them inside its `### input:work-order` fence.
  Red when: the texts are placed in `print_framed_spawn` in place of `render_handoff`.
- **AC5** — When the scaffold is filled only from the form lines of the rendered order and the hints
  of its own slots, one resolved fork included, its header says SPECCED and
  `python tools/check-spec-tokens.py --run-checks <spec path>` prints exit 0 for every check it runs.
  With the header then set to CLOSED,
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <spec path>` exits 0 too.
  Red when: the Acceptance line of the text loses its `Red when:` half, or the Open questions line
  loses its record from `options:` on.
- **AC6** — When `grep -c "Where the work order says it is complete" .claude/agents/gov-spec-writer.md`
  runs, it prints 2, and the same grep over the role's source prints 2.
  Red when: the source is edited and the agent file is not rendered again.
- **AC7** — When `grep -n "run-checks" help/roles.md tools/roles/README.md` runs, each file has a line
  that names the dispatcher as the one who runs it.
  Red when: either page is left as it is.
- **AC8** — When the main loop replays the shipped order twice on each of the held-out tasks s3 and
  s4, no grade is below today's 17/17 and 13/13, and the mean calls are below today's 83.5 and 29.0.
  Each replayed spec also grades READY by the plan's own grader: `unattended.sh --check-specs` over
  its build and unit does not name it as FORKED.
  Red when: a grade falls, a mean does not, or one replayed spec is named FORKED.
  figure: PINNED 2026-12-27, the "Held out" and "Round 3" tables of
  `memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md`.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `answered-calls self-test` · `check-wiring self-test` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

The arm is number 79, because aStraightErrand takes 78. It reads the form out of the rendered text:
from each form line it takes the backticked shape and puts words in its `<...>` parts, so the text is
the only source of the fill. Its fixture repository declares the spec format and the facts list, as
the one of `tools/check-spec-tokens.test.sh#check_run_verdicts` does, and its scaffold comes from
`gov_record.py new spec`. It asserts that a check ran before it reads a verdict.

The arm holds the fork line by check 12 at CLOSED and not by the planning verb, because the fixture
runs check 12 already and has no unattended kit. The two read one grammar. The fixture's conf sets
`FORK_ITEM_CUTOFF` and `FORK_RECORD_CUTOFF` at or before the scaffold's date, or the record goes
unread, and the arm proves that by the red case with the record cut.

New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC3 AC5 · a form line cut from the constant, the fork line's record cut, the marker constant changed, and each condition dropped in turn · `FLOOR_ASSERTIONS` by the arm's own count
New arm: tools/roles/render_agents.py · covers AC4 · a `gov-spec-writer` case in `check_frame_cases`, red with the helper's call removed · none

What no gate here checks: that an agent obeys the texts, that a dispatcher runs the owed command, or
that what a filled line says is true. The slow suites need the owner's typed opt-in, so they are owed
by name until then.

## 8. Open questions

- **F1** — Where does the opening stand? (a) First inside the order's own level-6 envelope. (b) Above
  the level-0 practices, as in the trial. RESOLVED (agent, 2026-12-27, delegated): (a) — text outside
  every envelope has no level, and the practices must stay ahead of the task. The replay of S8 tests
  this placement. options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2** — Does the prompt writer's copy of the order carry the texts? (a) Yes. (b) No, only the
  framed order does. RESOLVED (agent, 2026-12-27, delegated): (a) — the writer sees what its reader
  will get and does not ask for checks the order hands to the dispatcher. The copy is fenced content,
  so the checks on authored text pass over it, and I found no size bound on it. This is the one order
  of another role that changes. options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3** — What does an install without `check-spec-tokens.py` get? (a) Today's order. (b) The texts
  with other commands in them. RESOLVED (agent, 2026-12-27, delegated): (a) — a text with other
  commands was never tried, and that install's role file already names the checks to run there.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F4** — Where does the fill marker come from? (a) Spelled in `handoff.py`, and compared by the arm
  over a real scaffold. (b) Imported from the memory-tree kit. RESOLVED (agent, 2026-12-27,
  delegated): (a) — the import loads the whole index generator for one string.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-27 · initial draft.

## 10. Reuse audit

The seam is `tools/roles/handoff.py#render_handoff`, named by the scout's record
`2026-12-27-build-TOOL-aLeanOrder-1-reuse-scout.md` and read again in the code. The unit also reuses
`resolve_unit_spec`, `read_unfenced_lines`, `render_script_path` and `FRAME_BLOCK_SLOTS` as they are,
and follows `render_policy_blocks` for the shape of the helper. No existing function answers whether a
spec is unfilled, so that test is new. The scout read the house index whole at
`b8985a24`, and it changed no match.

I depart from the record in one place. It puts the closing block in the slot `return`. The trial put
it before the return's schema, which is the slot `contract`.

Before writing I filled a scaffold by the form lines alone in a scratch clone. Hygiene check 12 and the
spec tokens check passed. The other two checks could not run there, since the clone was sparse.

Recall terms used: `query.py "where does the roles kit render the work order a role agent is handed, and where would a fixed block of text for one role be added" --terms "work-order render_handoff template frame-slot framing spec-writer scaffold new-spec fill-marker run-checks lean-order prompt-writer"`
