# TOOL-dMendedMail-12 — the owner's ratification item declares its deadline, and its lapse parks the build

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 1 · advances TOOL-dPlacedRequest-110 · ratified 2026-12-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-12-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-12-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-12-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-12-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-12-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-12-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-12-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-12-4-builder.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

`item.build.ratify` waits on the owner and declares no bound, so gov's termination check excuses it with
a pending row whose build has landed. This unit declares the bound its four siblings declare, and an
`on-deadline` outcome that says what the runtime already does with a silent ratification: it parks the
build and decides nothing.

## 2. Scope (IN)

- **S1** — In `tools/loop/loop.toml`, the `item.build.ratify` row gains
  `deadline = "policy.run.owner-deadline"` and `on-deadline = "parked"`. Observed by AC1.
  **Readers:**
  by name: `tools/loop/termination.py` and `tools/loop/item-schema.toml`. No other code reads the two
  fields (§4).
  by value: `tools/loop/termination.py#check_wait` grades both and resolves the policy key through
  `tools/loop/termination.py#read_deadline_keys`; `tools/loop/termination.py#check_stale_rows` reads
  that `deadline` is present.
- **S2** — The same row's `outcomes` gains a third word, `parked`, and its `routes` gains
  `parked = "stand-in:{prefix}/runtime/owner_items.py"`. `ratified` and `rejected` keep their words and
  their route to `item.build.distill`. Observed by AC1, AC2.
  **Readers:**
  by name: `tools/loop/loop_lib.py` and `tools/loop/termination.py`.
  by value: `tools/loop/loop_lib.py#check_program` grades that each outcome has one route of a legal
  shape, over the set `tools/loop/loop_lib.py#derive_outcome_set` returns. No `[[transition]]` row names
  the item, and `tools/loop/breakpoints.py` tests no outcome word when it reads a release.
- **S3** — A comment above the row gives the reason in the words §4 "The change" shows. Observed by AC2.

## 3. Non-goals (OUT)

- The row `wait · item.build.ratify · run.owner-deadline · dWellOiledMachine` of
  `tools/loop/termination-pending.txt`. TOOL-dMendedMail-6 deletes it.
- Any file but `tools/loop/loop.toml`. The help text is already current: `help/runtime.md`, "Owner
  items", says a ratification gets one reminder and is then parked, and is never decided by silence.
- A caller that raises the `ratification` owner item when the gate is held. None exists at the base: the
  driver's `--close` refusal tells the run to park the question and hand off
  (`tools/unattended/unattended.sh#read_held_gates`).
- The release rule. `tools/loop/adapt.py#read_disposition_release` answers with any word a disposition
  record holds, before and after this unit.
- The other stale rows of the pending list, which units 13 to 15 of this build bound.

### Edges

- **hands-off** `TOOL-dMendedMail-6` — the declared deadline, without which deleting the pending row
  turns one stale finding into two `wait` findings on this item

## 4. Design

### What a lapse means

Neither existing outcome fits, and the records say why:

- `ratified` by silence is refused by the owner's design. The item is "held → until the owner's
  disposition record, a ratification `run.on-owner-question` never resolves"
  (`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-flow-steps.md@e0f261ed:296`).
- `rejected` is a verdict too. The same row says a rejected fork is re-classed as not major on its fork
  record, so a silent `rejected` would let a major fork through as a minor one.
- `TOOL-dScopedBuild-4`, the owner build's spec of this item, holds the build's exit while no owner
  disposition record stands (its S8 and F4). It states no lapse, and no other record of dScopedBuild
  does.
- `tools/runtime/owner_items.py#OWNER_ONLY_KINDS` holds `ratification`, and
  `tools/runtime/owner_items.py#decide_owner_items` never decides one. Past `run.owner-deadline` it
  parks the build, releases its lease and still takes a later owner answer, under every value of
  `run.on-owner-silence`.

The four siblings agree on the shape. Each names a lapse word that is not one of the owner's verdicts:

| Item | `on-deadline` | Route | What the lapse does |
|---|---|---|---|
| `item.entry.place-owner` | `ask` | `stand-in:{prefix}/memory-tree/backlog.py` | the unplaced request is filed as an ask |
| `item.adopt.practices` | `defaulted` | `end` | the adopt program ends on the default |
| `item.adopt.decisions-ratify` | `defaulted` | `end` | the candidate is neither ratified nor declined |
| `item.adopt.instructions` | `kept` | `end` | the unruled pair stays, held shrink-only |

So the item takes a third word. `parked` is the word the runtime's silence rule uses, and the route
names the tool that does it.

### The change

```toml
# Past the deadline the build is parked, never ratified or rejected: silence decides no ratification
# (OWNER_ONLY_KINDS of the runtime kit's owner_items.py), and a later owner disposition still releases it.
[[item]]
tag = "item.build.ratify"
# step, actor, needs, inputs, allowance, returns, witness and owner unchanged
outcomes = ["ratified", "rejected", "parked"]
routes = { ratified = "item.build.distill", rejected = "item.build.distill", parked = "stand-in:{prefix}/runtime/owner_items.py" }
deadline = "policy.run.owner-deadline"
on-deadline = "parked"
```

The row keeps its field order, and the two new fields follow `routes`, as in the siblings. The inner
comment line above is this spec's, not the file's. No `waits` is added: an owner actor alone puts the
item under the wait rule.

### Who reads the fields

| Reader | What it reads | Effect of this unit |
|---|---|---|
| `tools/loop/termination.py` | `deadline`, `on-deadline`, `waits` | the item passes `check_wait` with no pending row |
| `tools/loop/item-schema.toml` | the field names | none: the fields stay fixed against an overlay |
| `tools/loop/position.py` | none of the three | none |
| `tools/loop/budget.py` | none of the three | none |
| `tools/unattended/unattended.sh` | none of the three; its deadlines are leases' and mail's | none |
| `help/loop.md`, `tools/loop/README.md` | the fields' rule, in prose | none: neither states this item's fields |
| rendered views | the item's tag alone | none: no tracked view prints an item's outcomes or deadline |

The declaration is therefore static. It bounds the wait in the composition the termination check
grades. The act at the deadline stays the runtime's, on an item someone raised.

A pending row over a landed build prints stale whatever the item declares, so
`python tools/loop/termination.py check` still exits 1 until TOOL-dMendedMail-6 lands. That is why AC1
drops the row in memory.

### Files touched (estimate)

- `tools/loop/loop.toml`

## 5. Acceptance criteria

- **AC1** — When, with the edit committed, `python -c "import sys; sys.path.insert(0,'tools/loop'); import termination as t; c=t.read_termination_inputs('.'); c['pending']=[p for p in c['pending'] if p['subject']!='item.build.ratify']; print([f for f in t.check_wait(c) if 'item.build.ratify' in f[1]])"`
  runs from the repository root, it prints `[]`. At `e0f261ed` it prints two findings, no `deadline` and
  no `on-deadline`, PINNED on 2026-12-23.
  Red when: either field is missing, the key is no deadline key, or `on-deadline` names no outcome.
  The composition is read at HEAD, so an uncommitted edit still prints the two findings.
- **AC2** — When `grep -n -B3 -A13 'tag = "item.build.ratify"' tools/loop/loop.toml` runs, it prints
  the comment, the three outcomes, the three routes and the two new fields as §4 "The change" gives
  them, and `git ls-files tools/runtime/owner_items.py` prints that path.
  Red when: a word has no route, a verdict's route moved, or the stand-in names no tracked file.
- **AC3** — When `git grep -l 'item\.build\.ratify' -- help memory/guides memory/map memory/HYGIENE.md .claude AGENTS.md`
  runs, it prints `help/loop.md`, `memory/HYGIENE.md` and `memory/guides/UNATTENDED-VERBS.md` alone,
  PINNED at `e0f261ed` on 2026-12-23, and each line it matches names the item's tag and none of its
  outcomes, routes or deadline.
  Red when: a rendered page restates the row's old fields, so it went stale with this edit.

## 6. Gates

`loop definition` · `loop transition tables` · `loop termination` · `help reference pages` · `instruction render (one renderer of record)` · `codebase-map coverage + freshness`

`loop termination` is a held suite. It runs on the owner's typed `slow suites:` line, else it is named
OWED, and its `check` stays red until TOOL-dMendedMail-6 deletes the stale rows. No arm is added or
moved. No gate here checks that the build is parked at the deadline; the `owner-only` case of
`tools/runtime/owner_fixture.py` observes that for a raised item.

## 7. Open questions

- **F1 — What does `item.build.ratify` answer past its deadline?** §4 "What a lapse means" shows that
  neither `ratified` nor `rejected` can be it, since each is the owner's verdict given by silence.
  - (a) A third outcome `parked`, routed to the runtime tool that parks the build. The definition then
    says what the code does, and the owner's later disposition still releases the gate.
  - (b) A third outcome `parked`, routed back to `item.build.ratify`. It reads as "keep waiting", and
    `tools/loop/termination.py#derive_counted_graphs` skips an owner item's routes, so the check would
    pass an endless wait.
  - (c) A third outcome `defaulted`, routed to `item.build.distill`, the adopt siblings' word. The build
    would move on with a major fork unratified, against the "held until" rule above.

  Recommendation: (a).
  RESOLVED (agent, 2026-12-23, delegated): (a), under `handoff.py owner-question --kind fork`, which
  printed `resolve`.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
