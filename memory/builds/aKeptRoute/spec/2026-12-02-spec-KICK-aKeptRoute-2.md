# KICK-aKeptRoute-2 — a commit refused for a card reason lists every unmet card precondition, each with its command

**Status:** CLOSED · rev-2 · 2026-12-02 · node a · Tier-2 · base 7c685cecc · streams kickoff

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-build-KICK-aKeptRoute-1-agent-ledger.md](../build/2026-12-02-build-KICK-aKeptRoute-1-agent-ledger.md) | log | KICK-aKeptRoute-1 KICK-aKeptRoute-3 |
| [2026-12-02-build-KICK-aKeptRoute-2-1-acceptance-ledger.md](../build/2026-12-02-build-KICK-aKeptRoute-2-1-acceptance-ledger.md) | log | — |
| [2026-12-02-prompt-KICK-aKeptRoute-1-brief.md](../prompts/2026-12-02-prompt-KICK-aKeptRoute-1-brief.md) | research | KICK-aKeptRoute-1 KICK-aKeptRoute-3 |
| [2026-12-02-prompt-KICK-aKeptRoute-1-revision-3-brief.md](../prompts/2026-12-02-prompt-KICK-aKeptRoute-1-revision-3-brief.md) | research | KICK-aKeptRoute-1 KICK-aKeptRoute-3 |
| [2026-12-02-prompt-KICK-aKeptRoute-2-fix-brief.md](../prompts/2026-12-02-prompt-KICK-aKeptRoute-2-fix-brief.md) | research | — |
| [2026-12-02-review-KICK-aKeptRoute-1-diff-review-round1.md](../reviews/2026-12-02-review-KICK-aKeptRoute-1-diff-review-round1.md) | diff-review | KICK-aKeptRoute-1 KICK-aKeptRoute-3 |

<!-- /gen:spec-records -->

## 1. Goal

A commit is refused for a card reason by two arms of `tools/hooks/scratch-guard.js`, each naming one
condition, so a session fixes one and meets the next on its next call. This unit adds one reader of
a session's four card preconditions, and both arms end a refused commit with every precondition
that reader finds unmet and the command that meets each.

## 2. Scope (IN)

- **S1** — `readCardPreconditions`, the one reader: four rows in a fixed order, `ready`, `tree`,
  `route` and `item`, each `met`, `unmet` or `unjudged`, with what it found and the command that
  meets it, by §4's row table. It never throws: a row whose read fails is `unjudged`. Observed by
  AC2 to AC5.
- **S2** — `renderCardPreconditions`, the list a refusal ends with: one heading line and one line
  per `unmet` row, or nothing where no row is unmet. Observed by AC2 to AC4.
- **S3** — `checkOriented` reads its READY line and tree cell through the reader's `ready` and
  `tree` rows, and its refusal ends with the list. Observed by AC1, AC3 and AC4.
- **S4** — `runFreeAction` ends an `actions.free` refusal of a commit with the list. The refusal of
  any other act, and `checkFreeAction`'s own return, stay byte for byte. Observed by AC2.
- **S5** — No call admitted today is refused: the reader's `route` and `item` rows are read only
  once an arm has already refused. Observed by AC1 and AC6.
- **S6** — Four cases in `tools/hooks/actions-free.fixture.sh`, §4's case table, and five rows over
  them in the hooks suite, with `FLOOR_ASSERTIONS` raised by five. Observed by AC2 to AC5 and AC7.
- **S7** — `tools/hooks/README.md` states the list under its second check and under the
  `actions.free` arm. Observed by AC8.

## 3. Non-goals (OUT)

- The write gate's route refusal in `checkRouted`, and the spawn guard's item binding in
  `tools/roles/spawn-guard.js`. The brief's item 3 names both; the roster's unit is the commit's
  refusal, and the owner's prompt asks for a commit. A follow-up ask carries them.
- `checkFreeAction`'s two lines, which rule 9 of the spawn guard prints under its own prefix.
- A buildable-unit test on the `route` row. That is the write gate's question, asked at write time.
- A new refusal. No commit admitted at the base is refused, and no witness line moves.
- The sentence in `help/orientation-card.md`. KICK-aKeptRoute-1 writes that page in a parallel
  pass, so the sentence is handed to KICK-aKeptRoute-3.
- No kit version bump by hand, and no suite run by the pass.

### Edges

- **hands-off** `KICK-aKeptRoute-3` — the list observed over a card the real engine wrote, and the
  help page's sentence on what a refused commit lists

## 4. Design

### What the code does today

Read at `7c685cecc`, the hook's blob `04ccaa3b`.

- `tools/hooks/scratch-guard.js#checkOriented` parses the READY line and the tree cell itself
  (`tools/hooks/scratch-guard.js@04ccaa3b:1320` to `:1324`) and refuses naming one condition: the
  sentinel where there is no real READY line, else the tree (`:1327`). A card with neither names
  the sentinel alone.
- `tools/hooks/scratch-guard.js#checkFreeAction` refuses an act at `item — none` in two lines
  (`:3191`), and `runFreeAction` prints them (`:3204`). Its item is read from the card file by
  `tools/hooks/scratch-guard.js#readItemPointer`.
- `main` runs the orientation check first (`:3309`) and the `actions.free` arm last (`:3360`), so a
  commit that fails both is refused twice, one call apart.
- No arm refuses a commit for its route. The route is read by `extractRouteUnits` from the stored
  card `readCard` returns.
- The orientation check fails open: a throw inside it admits (`:3306` to `:3313`).

### The rows

```
readCardPreconditions({ sessionId, toplevel, common, card, keys, itemRefused })
  -> [ { key, state, what, command } ]   // in the order ready, tree, route, item
```

`card` is `readCard`'s answer where the caller holds one. `keys` names the rows to read, all four
by default. `itemRefused` is true where `checkFreeAction` has already refused.

| Row | `met` when | `unjudged` when | `command` for `unmet` |
|---|---|---|---|
| `ready` | the stored card holds a READY line that is not the sentinel | no card reads, or its header names `--card --replay` | `/session-kickoff` |
| `tree` | the card's tree cell is the commit's toplevel, both comparable | the same two | `cd <toplevel> && /session-kickoff` |
| `route` | the stored card's `## route` holds one `- unit:` line or more | no card reads | `bash <checker> --card --append --session <sid> < <body>`, the body's shape what `bash <checker> --brief-skeleton` prints; `/session-kickoff` where `ready` is unmet |
| `item` | the card file's `item —` line holds an instance key | no card file, no `## pointers`, another owner, no routed build, a skipped or malformed line, or `actions.free` reading `recorded-anything` | `bash <checker> --card --boundary --build <build> --session <sid>`, or run the act inside the item that owns it |

`<checker>` is `resolveKickoffChecker`'s path in comparable form, or the bare `manifest-check.sh`
where none resolves. The `item` row reads `readPolicyValue('actions.free', …)` only where
`itemRefused` is not set and the line reads `none`; an absent or refused read is
`read-only-probes`, as the arm reads it. Each row's read sits in its own `try`, and a throw is
`unjudged` with the error's first line as `what`.

### The list

```
Card preconditions this commit does not meet, each with the command that meets it:
  <key> — <what>: <command>
```

One line per `unmet` row, in row order. `unjudged` and `met` rows print nothing, and no `unmet` row
prints no heading.

### The two call sites

- `checkOriented` asks the reader for `ready` and `tree` at its step 6 and admits as today. At its
  step 7 refusal it asks for all four and returns `renderOrientationDeny`'s text followed by the
  list. The second read sits in a `try` of its own: a throw leaves the refusal standing and adds
  the line `Card preconditions not listed: <message>`.
- `runFreeAction`, where `checkFreeAction` returned a refusal and `deriveActClass` reads `commit`,
  resolves the toplevel and the common dir, asks for all four with `itemRefused` set, and prints
  the list after the arm's lines and its note. The same `try` rule holds.

Both functions join `module.exports`.

### The cases

Each case plants its own stored card and card file, and pipes one payload to the copied hook. The
policy stub answers `read-only-probes` in all four.

| Case | Stored card | Card file | Call | Line holds |
|---|---|---|---|---|
| `commit-item` | real READY, the scratch tree, a route | `item — none` | `git commit -m x`, then `echo x > f` | the commit: exit 2, the arm's two lines, the heading, an `item —` row naming `--card --boundary --build tFix`, no `ready —`, `tree —` or `route —` row. The write: exit 2 and no heading |
| `commit-tree` | real READY, another tree, a route | `item — none` | `git commit -m x` | exit 2, the orientation refusal, then `tree —` and `item —` rows and no other |
| `commit-unoriented` | the sentinel, another tree, no route | no `## pointers` | `git commit -m x` | exit 2, the orientation refusal, then `ready —`, `tree —` and `route —` rows, the route's command `/session-kickoff`, and no `item —` row |
| `commit-unreadable` | the sentinel, the scratch tree, no route | a directory at its path | `git commit -m x` | exit 2, the orientation refusal, `ready —` and `route —` rows, and no `item —` row |

At the base every one of the four commits exits 2 with no heading, so each row is red there.

### What it does not check

- A card file and a stored card that disagree. The door of KICK-aKeptRoute-1 keeps them agreeing,
  and the cases plant each alone.
- That a listed command succeeds. The route append can still meet a route rule.
- A refusal that is a throw: `the actions.free arm threw` stays one line with no list.

### Inventory

| Name | Kind |
|---|---|
| `readCardPreconditions` | function, `js.function` camel |
| `renderCardPreconditions` | function, `js.function` camel |
| `commit-item`, `commit-tree`, `commit-unoriented`, `commit-unreadable` | fixture cases |

### Files touched (estimate)

- `tools/hooks/scratch-guard.js`
- `tools/hooks/actions-free.fixture.sh`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/README.md`
- `memory/builds/aKeptRoute/build/2026-12-02-build-KICK-aKeptRoute-2-1-acceptance-ledger.md`, the unit's
  acceptance ledger: a log record whose `**Evidences:** KICK-aKeptRoute-2` block answers every AC of
  this spec
- `memory/map/generated/symbols.json`, regenerated by `python tools/codebase-map/gen_map.py
  --write` and staged in the unit's commit

### Alternatives rejected

- **One reader behind every card refusal, the write gate's and the spawn guard's too.** The brief's
  item 3. It writes `tools/roles/spawn-guard.js`, outside the files the build gives this unit, and
  the write gate's refusals are pinned word for word by its own arms.
- **The list composed inside `checkFreeAction`.** Rule 9 of the spawn guard would print it for a
  spawn, which is no commit.
- **All four rows read on every commit.** An admitted commit would pay a card file read and, at
  `item — none`, a second policy read.

## 5. Production-readiness checklist

- security: N/A — no new write, input or surface; the list prints paths and ids the two arms
  already print.
- perf / scale: an admitted commit reads what it reads today; a refused one adds a card file read
  and at most one policy read.
- error / empty / loading states: a row that cannot be read is `unjudged`; a list that throws adds
  one line and the refusal stands.
- observability: the list is the observation; nothing is logged.
- risks: the orientation check fails open, so the list is composed outside the decision.
- testing: four fixture cases, five suite rows, each red at the base.
- migration: N/A — text added to two refusals.
- user docs: `tools/hooks/README.md` here; the help page's sentence in KICK-aKeptRoute-3.

## 6. Acceptance criteria

The fixture command is `bash tools/hooks/actions-free.fixture.sh --plant <case>`.

- **AC1** — When the fixture runs `probes-item`, every `git commit -m x` line reads `exit 0` and
  `(empty stderr)`, as at the base.
  Red when: the reader's `route` or `item` row is read before an arm refuses and its failure
  refuses an admitted commit.
- **AC2** — When the fixture runs `commit-item`, the commit's line holds what §4's case table
  names, and the write's line holds `exit 2` and no `Card preconditions`.
  Red when: the list is absent from the commit, or rides the refusal of another act.
- **AC3** — When the fixture runs `commit-tree`, its line holds the orientation refusal, a
  `tree —` row and an `item —` row.
  Red when: the refusal names the tree alone, and the item waits for the next call.
- **AC4** — When the fixture runs `commit-unoriented`, its line holds `ready —`, `tree —` and
  `route —` rows and no `item —` row.
  Red when: a card with no real READY line and another tree names the sentinel alone.
- **AC5** — When the fixture runs `commit-unreadable`, its line holds `exit 2`, the orientation
  refusal and no `item —` row.
  Red when: the `item` row's throw escapes, the check fails open, and the commit is admitted.
- **AC6** — When `sed -n '/^function checkOriented(/,/^}/p' tools/hooks/scratch-guard.js` is read,
  the first `readCardPreconditions` call names `ready` and `tree` alone, and the second sits after
  the `checkAuthorizedReadme` call.
  Red when: the route or the item is read on a commit that is then admitted.
- **AC7** — When `grep -n -B3 '^FLOOR_ASSERTIONS=' tools/hooks/scratch-guard.test.sh` runs, the pin
  reads five above the pin it found, under a RAISED line naming `KICK-aKeptRoute-2`.
  Red when: the pin is unmoved.
  figure: the pin was 884 at `7c685cecc`; five is DERIVED from §4's case table.
- **AC8** — When `grep -c 'Card preconditions' tools/hooks/README.md` runs, it prints 2 or more.
  Red when: the README still says a refusal names one condition.

## 7. Gates

`scratch-guard self-test` · `spawn-guard self-test` · `format-guard self-test` · `unattended-build self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `policy fixtures` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

New arm: tools/hooks/scratch-guard.test.sh · covers AC2 AC3 AC4 AC5 · five rows over the four `commit-` cases; staged RED by running the four cases from a detached worktree of `7c685cecc` holding this unit's fixture file, where no line holds the heading · `FLOOR_ASSERTIONS` 884 -> 889

The scratch-guard suite is slow: it does not run in the pass, and runs at the close only on the
owner's typed opt-in. The close runs the bar once.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-02 · initial draft from brief `2026-12-02-prompt-KICK-aKeptRoute-1-brief`, item 3,
  held to the roster's unit: the commit's refusal. Grounded at `7c685cecc`.
- rev-2 · 2026-12-02 · §4 Files touched · §7 · folded the three rulings of revision brief
  `2026-12-02-prompt-KICK-aKeptRoute-1-revision-3-brief`, the third build pass's divergence on two paths
  the commit hooks require, and its amended ruling 2. Files touched gains the unit's acceptance
  ledger and `memory/map/generated/symbols.json`. The leg line gains `recall floor` and
  `recall floor arms`, the two legs those paths' guards trip. No scope, design or AC moves.

## 10. Reuse audit

The seams this unit extends, all in `tools/hooks/scratch-guard.js`: `readCard` for the stored card,
`extractRouteUnits` for the route, `readItemPointer` for the item, `readPolicyValue` for the key,
`resolveKickoffChecker` for the commands, and the scratch repository of
`tools/hooks/actions-free.fixture.sh`. No existing seam fits the list itself:
`tools/codebase-map/reuse_lookup.py` over "list every unmet precondition in one hook refusal with
the command that fixes each" returned name-stem matches on `refusal` and `list`, none a reader of
card state. Recall named no prior unit that joins the two arms' refusals.

Recall terms used: `python tools/memory-recall/query.py "which seam locks a node-local file two sessions write, and how does the orientation card keep its appended route across a replay" --terms "write_dir_lock_wait gov_feed_sh orientation card tail route re-key print_rekeyed_card write_card_parts lost update temp rename boundary append"`
