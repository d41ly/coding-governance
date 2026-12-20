# TOOL-dWellOiledMachine-1002 — the prompt intake's item, `item.entry.intake`, declared at the head of the loop's entry program

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base ce47cf6a0 · streams tooling · order 94 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1002-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1002-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1002-deviation-1639.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1002-deviation-1639.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1002-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1002-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The prompt intake hook is built, and the loop definition does not name it. The entry program opens at
`item.entry.orient`, under a comment saying the intake item joins when this build declares it. This unit
declares that item and makes it the one `item.entry.orient` needs. A later build can then fix its witness
row and read that the intake kind has landed.

The scope is the folded item S9 of spec 4, with its criterion AC9, read whole at
`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-4.md@bc6f1495:102-120`.

## 2. Scope (IN)

- **S1** — The row. `tools/loop/loop.toml` gains the `[[item]]` row of §4 "The row", tag
  `item.entry.intake`, directly above `item.entry.orient`. Observed by AC1, AC2 and AC3.
- **S2** — The need. The `needs` of `item.entry.orient` becomes `["item.entry.intake"]`, and nothing else
  of that row changes. Observed by AC2 and AC4.
- **S3** — The comment. In the entry program's comment, the sentence saying the item joins later is
  replaced by one naming `item.entry.intake` as the prompt hook's item and the one `item.entry.orient`
  needs. The comment's first sentence, which lists what the program does, opens with the prompt's intake.
  Observed by AC4.
  **Readers:**
  by name: `tools/loop/loop.toml`, the one file under `tools/` that spells the sentence;
  by value: NO VALUE READERS, since a TOML comment is read by no parser.
- **S4** — The page. The section "The entry items" of `help/loop.md` counts seven items, gains the
  `item.entry.intake` row above `item.entry.orient`'s, and gives `item.entry.orient` that need. One
  paragraph says what `recorded`, `skipped` and `refused` mean, and that a refused prompt is typed again
  by its owner. Observed by AC5.

## 3. Non-goals (OUT)

- The rest of folded spec 4. Its S1 to S8 are built at this base: the record, the writer, the reader, the
  owner scoping, the pack, the registry row, the page and `request.py key -`
  (`tools/runtime/intake.py`, `tools/runtime/intake.fragment.json`, `tools/memory-tree/record-kinds.toml`).
- The item's `[[fixed-row]]` in `tools/loop/item-schema.toml`. The owner gave it to TOOL-dRankedPlan-10
  S9 on 2026-12-04 (decision PLAY-dClosedLoop-1005, edge E2), and that unit closes
  TOOL-dDeclaredLoop-108. This unit neither writes it nor closes that ask.
- An any-of need with a fallback for a harness that has no prompt-submit event. The fold's record leaves
  that choice to the owner (`2026-12-04-build-TOOL-dWellOiledMachine-1-askfold.md`, "Fold outcome"), and
  the folded text rules the plain need written here. No item exists that an any-of could name. §4 says
  why the plain need holds nobody today.
- Wiring the `intake` pack into this repository's own hook table. `help/runtime.md` says it is not wired,
  and declaring the item does not wire it.
- No edit to the CLOSED spec 4 (P19).

### Edges

- **consumes-from** external — the intake hook, its receipt and its reader (TOOL-dWellOiledMachine-4), and its failing exit (TOOL-dWellOiledMachine-75), both CLOSED and built at the base
- **consumes-from** external — the entry program and its six rows (TOOL-dPlacedRequest-3), which hands this build the item and the need
- **hands-off** external — TOOL-dRankedPlan-10 S9, which writes the `[[fixed-row]]` over the row S1 declares, and whose reader takes the declared item as the sign that the intake kind landed

## 4. Design

### The row

```toml
[[item]]
tag = "item.entry.intake"
step = "none"
actor = "hook:UserPromptSubmit"
needs = []
inputs = ["layer.runtime:the owner's prompt and session id from the UserPromptSubmit payload"]
allowance = "the request's .md and .intake files under <git-common-dir>/requests/"
returns = "the intake receipt"
outcomes = ["recorded", "skipped", "refused"]
witness = { class = "hook-record", by = "the receipt intake.py hook appends to <git-common-dir>/requests/<key>.intake, read by intake.py show" }
owner = "dWellOiledMachine"
routes = { recorded = "item.entry.orient", skipped = "item.entry.orient", refused = "stand-in:{prefix}/runtime/dispatch.js" }
```

Every value is the folded text's but one, the `refused` route, which §8 F1 decides.

### What each outcome is, in the code at the base

| Outcome | When | Read at |
|---|---|---|
| `recorded` | an `owner: yes` session's prompt is written and a receipt appended | `tools/runtime/intake.py#run_hook` |
| `skipped` | an act's or a machine's session, a session with no binding, or an empty prompt; nothing is written | the same function |
| `refused` | the write fails, the pack exits 1, and the dispatcher refuses the prompt under `runtime.hook-failure` `closed` | `tools/runtime/intake.py#main`, `tools/runtime/dispatch.js` |

The folded text says a failing hook exits 2. TOOL-dWellOiledMachine-75 made that exit 1, since the
dispatcher shows a `record` pack's exit 2 and never obeys it. The outcome is the same. Under
`hook-failure` `open` the prompt is admitted with no receipt, and the dispatcher journals the failure.
The receipt witnesses `recorded` alone: the other two outcomes leave none.

### Why `refused` does not route back to the item

The folded route sends `refused` to `item.entry.intake` itself. The `counted` rule of
`tools/loop/termination.py#check_counted` refuses an item that routes to itself unless the outcome is
drawn on the budget or declared a wait. Over the definition's rows with the folded route, the plant
`stage-self-loop-drawn` was MISSED on `counted · item.entry.intake -> item.entry.intake`. With the
dispatcher as the target it held (PINNED 2026-12-19, rows patched in memory).

The dispatcher is also what happens. It refuses the prompt and the flow ends there. The owner's next
prompt is a new `UserPromptSubmit` event, which enters the program at this item again, because the item
needs nothing.

### What a new entry item moves, and what it does not

| Reader | Effect |
|---|---|
| `check_program`, `check_witness_classes`, `check_item_declarations` of `tools/loop/loop_lib.py` | the row and the need are graded; `hook` is an `ACTOR_KINDS` member and `hook-record` a declared class |
| `tools/loop/termination.py#check_reachable` | the walk opens at `item.entry.intake`, which needs nothing, and reaches `item.entry.orient` by its routes |
| `tools/loop/position.py#derive_position_into` | none: it derives a next item only where the build's step is not `none`, so no entry item's need is read at run time |
| `tools/runtime/next.py --check-commands` | none: it reads `[[command]]` rows of the kits, and this unit adds no command |
| `tools/loop/stage_coverage.py` | none: it joins `[[hook]]` rows and step exits, and an entry item is neither |
| An adopter's overlay patching `item.entry.orient` | its `amends` pin is stale once S2 moves the row, and the composition says so, as for any gov row |

So the new need holds no session on any harness today. It states the order, and a build that later
dispatches the entry program must settle the fallback before it reads the need.

### Files touched (estimate)

- S1, S2, S3: `tools/loop/loop.toml`
- S4: `help/loop.md`

No gate leg is added, so the rendered leg table does not change. Neither file is on the kickoff
manifest's `watch:` line, so its stamp does not move. The kit README names no entry item, and no
codebase-map artifact names an `[[item]]` tag, so neither changes.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `item.entry.intake` | `[[item]]` tag | none |
| `recorded`, `skipped`, `refused` | outcome words of that item | none |

### Alternatives rejected

- **The item factory, `loop_items.py new`.** It takes a gov step and refuses any other, and an entry item
  sits in no step (`tools/loop/loop_items.py#run_new`). The six sibling rows are written by hand too.
- **`returns = "record-kind.intake"`.** No item takes that kind as an input, so the version join would
  have nothing to check, and the folded text names the receipt.

## 5. Production-readiness checklist

- security — N/A — a declaration. The hook, its redaction and its owner scoping do not change.
- perf / scale — N/A — one more row read with the rest.
- error / empty / loading states — each way the hook ends has an outcome in §4's table.
- observability — `loop_lib.py declaration --item item.entry.intake --json` prints the item.
- risks — the item is declared while this repository has not wired the pack, so here it names a hook
  that does not run yet. §3 leaves the wiring out, and nothing reads the need at run time.
- testing — the criteria in §6. §7 says why no arm is added.
- migration — an overlay that amends `item.entry.orient` re-pins it, the composition's usual answer.
- user docs — `help/loop.md` (S4).

## 6. Acceptance criteria

- **AC1** — When `python tools/loop/loop_lib.py declaration --item item.entry.intake --json` runs, it
  exits 0 and prints `"actor": "hook:UserPromptSubmit"`, `"step": "none"`, the three outcomes, and a
  witness of class `hook-record`.
  Red when: the row is absent, and the verb prints `no [[item]] row declares item.entry.intake`, exit 1.
  fixture: the verb reads the composition at HEAD, so it is run after the pass's commit, or in a scratch
  repository holding it.
- **AC2** — When a probe calls `check_item_composition` of `tools/loop/loop_items.py` over the rows of
  the edited definition, no refusal names an `item.entry.` tag. With `item.entry.intake` added to the `fixed`
  set, none does either. With that set and the `item.entry.intake` row taken out of the rows, the
  refusals hold both `needs item.entry.intake, which no [[item]] row declares` and `the [[fixed-row]]
  item.entry.intake` with `names no declared item`.
  Red when: the row or the need is missing, so the last run lacks one of the two refusals, or the row
  carries a field the checks refuse.
- **AC3** — When `python tools/loop/termination.py --fixture --plant stage-self-loop-drawn` runs, it exits
  0 and prints `held`. The plant composes every item of the definition and owes no finding at all.
  Red when: `refused` routes back to `item.entry.intake`, a cycle no draw or wait counts.
- **AC4** — When `grep -n 'needs = \["item.entry.intake"\]' tools/loop/loop.toml` runs, it prints one
  line, inside the `item.entry.orient` row, and
  `grep -c "when dWellOiledMachine declares it" tools/loop/loop.toml` prints 0.
  Red when: `item.entry.orient` still needs nothing, or the comment still defers the item.
- **AC5** — When `grep -n "item.entry.intake" help/loop.md` runs, it prints the item's own table row and
  the `item.entry.orient` row, and `grep -c "six items tagged" help/loop.md` prints 0.
  Red when: the page counts six items, or shows `item.entry.orient` needing none.

## 7. Gates

`loop item kind` · `loop definition` · `loop termination` · `loop definition fixtures` · `loop position fixtures` · `loop stage coverage` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

No arm is added. The row is data under checks that already hold a failing case for each way it can
break: an undeclared need, a fixed row naming no item, and an undrawn self-route each have one. The arm
pinning this row against an overlay is TOOL-dRankedPlan-10 S9's `supersede-intake`.

What these gates do not check: that the hook runs, which is the runtime kit's fixture; and that
`item.entry.orient` keeps this need, which AC4 observes once.

## 8. Open questions

- **F1 — Where does `refused` route?** The folded text routes it to `item.entry.intake`, which the
  `loop termination` gate refuses as an uncounted cycle (§4), so veto 1 discards that form bare.
  (a) The dispatcher, as a stand-in, `stand-in:{prefix}/runtime/dispatch.js`: the tool that refuses the
  prompt today, with the retyped prompt a new event.
  (b) The item itself under `waits = ["refused"]`, with a deadline and an `on-deadline` of `skipped`.
  Past the deadline the flow would go on to `item.entry.orient` with no record of the prompt, which is
  what spec 4 §8 F1 chose failing closed to prevent.
  (c) The item itself under `draws = { refused = "route-back" }`. The hook draws nothing, so the mark
  would be false, and `tools/loop/termination.py` trusts it as written.
  A row in `tools/loop/termination-pending.txt` is no option, since that list only shrinks.
  RESOLVED (agent, 2026-12-19, delegated): (a), the one form that passes the gate and says what the code
  does. options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

The folded spec's own forks are settled and built. F1, failing closed, is why `refused` exists. F3 is
`request.py key -`. F4, left open there, landed as its option (b): the `intake` row of
`tools/memory-tree/record-kinds.toml` holds `<git-common-dir>/requests/*.intake`, the receipt S1 names.

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1002-adopt-brief:
  spec 4's folded S9 and AC9 as S1 to S3, its `refused` route changed by F1, and the help page as S4.

## 10. Reuse audit

The seam extended is the entry program of `tools/loop/loop.toml`, whose segment `entry` is already one of
`PROGRAM_SEGMENTS` in `tools/loop/loop_lib.py`, so no code changes. The route form is the stand-in that
`item.entry.mailbox-answer` and the placing items use. The item's content is the hook TOOL-dWellOiledMachine-4
built. The build's scout record is `2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md`.

Recall terms used: `python tools/memory-recall/query.py "how does item.entry.intake join entry.orient's needs when the prompt intake hook lands" --terms "item.entry.intake entry.orient needs hook-record UserPromptSubmit intake receipt fixed-row counted cycle termination harness prompt-submit"`
