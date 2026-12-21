# TOOL-dWellOiledMachine-1001 — a loop item's `script` and `allow`, rendered on its work order and handed to its act's named call

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base ce47cf6a0 · streams tooling · order 92 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1001-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1001-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1001-deviation-1638.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1001-deviation-1638.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1001-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1001-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

An `[[item]]` row of the loop can name the harness script its act calls and the shell commands that act may
run. Both show on the item's work order, and both reach the act's named call. Today nothing in production
supplies either, so every act may run no shell command from its main loop.

This is the folded item S10 of spec 1, with its criterion AC11, read at
`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-1.md@d2095d18:163`. Spec 1 is
CLOSED and as built without it.

| Part of S10 | At base ce47cf6a0 | Here |
|---|---|---|
| the item row's two keys, checked and passed through | not built | S1 |
| the `### script` and `### allow` blocks | not built | S2 |
| the route from the item to the named call | the two ends exist, nothing joins them | S3, S4 |
| the named call's `script`, `workflow` and `allow`, and the judging of a shell call | built, TOOL-dWellOiledMachine-7 | — |
| the stage rows read by harness, S11 of the same blob | built, TOOL-dWellOiledMachine-975 | — |

## 2. Scope (IN)

- **S1** — The two keys of an `[[item]]` row, in the loop kit.
  - `tools/loop/loop_lib.py#derive_composed_declaration` passes `script` and `allow` through into the
    declaration, each null where the row has none.
  - `tools/loop/loop_lib.py#check_item_declarations` refuses a `script` that is not a non-empty string and
    an `allow` that is not a list of non-empty strings, each refusal naming the item, the key and the value.
  - `tools/loop/item-schema.toml` gains one `[[field]]` row per key: `script`, a fixed scalar, and `allow`, a
    set whose widening direction is `add`.
  - The field comment at the head of `tools/loop/loop.toml` names both keys.
  - Observed by AC1 and AC2. The two schema rows are observed by AC2's last command.
- **S2** — The two blocks, in the roles kit.
  - `WORK_ORDER_LAUNCH_BLOCKS` in `tools/roles/roles_lib.py` holds the heads `### script` and `### allow`,
    apart from `WORK_ORDER_BLOCKS`.
  - `tools/roles/handoff.py#render_work_order_blocks` renders both: the path, and one `- <entry>` line per
    entry, each `none` where the declaration carries none.
  - Both heads take the frame slot `boundaries`, as `### allowance` does.
  - `tools/roles/handoff.py#check_handoff` keeps requiring the five blocks it requires today, so an older
    work order stays valid. Observed by AC3, AC4 and AC5.
- **S3** — `tools/loop/position.py#derive_frontier` adds `script` and `allow` to an entry where the composed
  row declares them, and neither key where it does not. `next` is the frontier's first entry, so it carries
  them too. Observed by AC6.
- **S4** — `tools/runtime/supervise.py#write_act_binding` adds the answer's `allow` to the work order it hands
  `tools/runtime/act_binding.py#write_named_call`, for a supervisor's act and a hosted one alike. `script`
  and `workflow` stay on the hosted path alone (§8 F3). `run_relaunch` in the same file hands on the
  `allow` of the dead act's named call. Observed by AC7 and AC8.
- **S5** — The documents: `help/loop.md`, `help/roles.md`, `help/runtime.md`, `tools/loop/README.md`,
  `tools/roles/README.md` and the module texts that say five blocks or say that no work order carries the
  two keys. Observed by AC9.

## 3. Non-goals (OUT)

- No tracked item gains either key. The unit is dark until a row declares one, so no act's grant changes on
  landing.
- No `workflow` key on an item. A hosted act whose script serves two workflows is refused by
  `write_named_call`, as today.
- No supervisor act that calls a Workflow. `tools/runtime/launch.py#render_session_text` renders its args
  without `act`, so such a call would be denied (`tools/runtime/act_binding.py@3d6d6e89d14b:53`).
- No change to what `tools/runtime/act-binding.js` judges, or to the `permissions` a launch is granted.
- No check that a `script` names a file or that an `allow` entry parses as a permission rule. The named call
  refuses a script no stage row names, and a rule that matches nothing admits nothing.
- No reader that parses the two blocks (§8 F2).
- No edit to any CLOSED spec (P19).

### Edges

- **consumes-from** external — TOOL-dWellOiledMachine-7's `write_named_call` and its judging of a main-loop shell call, as built
- **consumes-from** external — TOOL-dWellOiledMachine-975's `handoff.py stage-rows`, which the named call reads a declared script through
- **hands-off** external — the first item that declares `script` or `allow`, which is its own unit and its own grant
- **hands-off** external — the act id in the args of a supervisor's Workflow act, which `render_session_text` does not carry

## 4. Design

### What supplies the two values today

`write_named_call` reads `script`, `workflow` and `allow` off the work order it is handed, and takes an
absent `allow` as the empty list (`tools/runtime/act_binding.py@3d6d6e89d14b:187`). Its one caller is
`write_act_binding`. That function builds the work order itself from the position engine's `next` entry. It
copies `script` and `workflow` only on the hosted path, and it never sets `allow`
(`tools/runtime/supervise.py@ccd5877a88e4:541`). The position engine's entry holds `item`, `unit`, `actor`
and `key` and no more (`tools/loop/position.py@60153638f75b:613`). So outside the fixtures, which plant
`script` in a position answer, every named call reads `tool` `none` and `allow` `[]`.

### How the values travel

```text
[[item]] row ── composed at the build's pin ──┬─ declaration verb ── render --item ── ### script, ### allow
                                              └─ position engine's next ── write_act_binding ── write_named_call
```

One row feeds both routes. The blocks tell the agent and any later reader what the act may do. The named call
is what the hook enforces. The runtime never reads the rendered text, so a hand-edited work order cannot
widen a grant.

### The row and its checks (S1)

```toml
script = "tools/workflows/tier2-review.js"   # from the repository top
allow  = ["Bash(git status:*)"]              # permission-rule entries
```

The refusals read `the item <tag> script <value> is not a non-empty string` and `the item <tag> allow <value>
is no list of non-empty permission-rule strings`. They are made before the role branch of the loop, whose
`continue` would skip them for an unarmed or pending role. An empty `allow` list is admitted and renders
`none`. A key that is absent is not checked.

In the schema, `script` declares no `widens`, so it is fixed by its undeclared class. A repository sets it on
its own item and never patches gov's. `allow` declares `widens = "add"`, so an amendment adding an entry to a
gov item is a widening and is held for the owner, as one to `inputs` is. The schema's head comment says no
gov row carries either yet, as it does for `upstream`.

### The blocks (S2)

`render_work_order_blocks` returns seven texts. Its own zip takes `WORK_ORDER_BLOCKS` and then
`WORK_ORDER_LAUNCH_BLOCKS`. Its caller in the render zips the same heads a second time
(`tools/roles/handoff.py@934c85e645d8:1600`), and a zip over five heads would drop the two new blocks without
a word. So the caller takes each head from the text's own first line, as the framing line below it already
does, and the second list is gone.

`FRAME_BLOCK_SLOTS` maps both heads to `boundaries`. The frame is a stable sort by slot, so the work order
reads `### allowance`, `### script`, `### allow`, and the return contract stays last (§8 F1).

One hook reads `### allowance`, so it was checked against the new neighbour. The scratch guard matches the heading
whole and ends the block at the next heading (`tools/hooks/scratch-guard.js@e14bf31f304b:2438`), so
`### allow` is not read as a second allowance and no `allow` entry is read as a write path.

### The position entry (S3)

The entry gains a key only where the row's value is present and non-empty. So today's output is the same
bytes, and the `next —` line does not change. The instance key is computed from the item, the unit and the
witness inputs, and it does not move.

### The act (S4)

`write_act_binding` adds `allow` outside its `hosted` branch. `run_relaunch` builds its entry from the fields
the supervisor holds for the act, and an act adopted from an older supervisor holds only its journal's. So
`allow` is read there from the dead act's named call, `read_named_call(a["act"], a["ws"])`, which every
launched act has. A named call that does not read gives no `allow`, and the relaunched act runs no shell
command.

A supervisor act whose item declares a `script` still runs headless. `read_act_cap` sizes its slots from that
script, so it reserves the script's largest stage for one session. That over-reserves and never under-reserves.

### Files touched (estimate)

- S1: `tools/loop/loop_lib.py`, `tools/loop/item-schema.toml`, `tools/loop/loop.toml`, its head comment alone
- S2: `tools/roles/roles_lib.py`, `tools/roles/handoff.py`, `tools/roles/render_agents.py`, arm 25's
  `FRAME_ORDER`, and `tools/roles/adopt-roles.test.sh`, arm 35
- S3: `tools/loop/position.py`
- S4: `tools/runtime/supervise.py`, `tools/runtime/run.py`, its `hosted-act` plant alone
- S5: `help/loop.md`, `help/roles.md`, `help/runtime.md`, `tools/loop/README.md`, `tools/roles/README.md`

### What is not re-rendered

- The leg table `tools/gate-legs.json`: no leg is added and no guard changes.
- The kickoff manifest: no file above is on the `watch:` line of `memory/guides/SESSION-KICKOFF.md`, so no
  re-stamp is owed.
- The map: this design adds constants and plants and no function. A builder that adds one re-renders
  `memory/map/generated/symbols.json` with `python tools/codebase-map/gen_map.py --write`, in the same commit.

### Alternatives rejected

- **The two heads added to `WORK_ORDER_BLOCKS`.** `check_handoff` would then refuse every item work order
  rendered before this unit.
- **An `allow` journal field on `act-launch`.** The named call already holds the list, once per act, so a
  second copy could differ from the one the hook reads.

## 5. Production-readiness checklist

- security — the list is empty by default and only a committed, composed row fills it. An added entry on a
  gov item is held for the owner. The rendered text grants nothing.
- perf / scale — about 30 bytes on each item work order. No process is added to a launch.
- error / empty / loading states — absent, empty and unreadable all end in `none` or the empty list, which
  admits nothing.
- observability — the work order shows both values, and `<act>.named.json` holds the `allow` in force.
- risks — a declared script over-reserves slots for a supervisor's act (§4). An `allow` entry wider than its
  author meant is admitted as written, since nothing here grades a rule's reach.
- testing — the criteria in §6 and the arms in §7.
- migration — none. Both keys are optional and an older work order passes `check`.
- user docs — S5.

## 6. Acceptance criteria

- **AC1** — When
  `python -c "import sys; sys.path.insert(0, 'tools/loop'); import loop_lib as l; r = dict(tag='item.fx.a', step='step.build', actor='command:fx', inputs=['layer.flow:x'], allowance='none', returns='r', outcomes=['done'], witness={}); f = lambda **k: [l.derive_composed_declaration(dict(r, **k), None, (), 'fx').get(n, 'absent') for n in ('script', 'allow')]; print(f(script='a.js', allow=['Bash(git status:*)']), f())"`
  runs, it prints `['a.js', ['Bash(git status:*)']] [None, None]`.
  Red when: a key is dropped on the way. Before this unit all four values read `absent`.
- **AC2** — When `python tools/loop/loop_lib.py --fixture --plant allow-not-list` runs, it exits 1 and prints
  a `loop: refused` line holding `allow 'x'`. When `python tools/loop/loop_lib.py --fixture --plant script-empty`
  runs, it exits 1 and prints one holding `script ''`. And
  `python -c "import sys, tomllib; print([(f['name'], f['shape'], f.get('widens')) for f in tomllib.load(open(sys.argv[1], 'rb'))['field'] if f['name'] in ('script', 'allow')])" tools/loop/item-schema.toml`
  prints `[('script', 'scalar', None), ('allow', 'set', 'add')]`.
  Red when: a string `allow` passes as a list of its letters, an empty path passes, or a patch of either key
  meets no schema row.
- **AC3** — When
  `python -c "import sys; sys.path.insert(0, 'tools/roles'); import handoff as h; f = lambda **d: h.render_work_order_blocks('item.fx.a', d, [], [])[5:]; print(f(script='a.js', allow=['Bash(git status:*)', 'Bash(git log:*)'])); print(f())"`
  runs, its first line holds `### script\n\na.js` and
  `### allow\n\n- Bash(git status:*)\n- Bash(git log:*)`, and its second line holds `none` under each head.
  Red when: either block is missing or carries another value. Before this unit both lines print `[]`.
- **AC4** — When `python tools/roles/handoff.py render --role gov-builder --item item.build.unit-pass --stdout`
  runs with the `--build`, `--unit`, `--allowance`, `--input spec=` and `--input prompt=` values of a unit of
  this build, the `### ` headings from `### allowance` on read `### allowance`, `### script`, `### allow`,
  `### return`, `### witness`, and the two new blocks read `none`. In a scratch clone whose committed
  `item.build.unit-pass` row carries `script = "tools/workflows/tier2-review.js"` and
  `allow = ["Bash(git status:*)"]`, the same command prints both values under those heads.
  Red when: the render's second pairing of heads and texts still stops at five.
  fixture: a clone under `%TEMP%`, its `tools/loop/loop.toml` edited and committed there.
- **AC5** — When
  `python tools/roles/handoff.py check memory/builds/aNamedWedge/prompts/2026-12-16-prompt-TOOL-aNamedWedge-1-12-builder.md`
  runs, it exits 0 over a work order that names an item and holds neither new block.
  Red when: the two heads join the blocks `check_handoff` requires.
- **AC6** — When `python tools/loop/position.py --fixture --plant frontier-launch` runs, it exits 0 and its
  last line ends in `held`. Its first frontier entry and `next` carry the planted `script` and `allow`, and the
  second entry, whose row declares neither, has neither key.
  Red when: the entry drops a declared key, or adds a null one to an item without it.
- **AC7** — When `python tools/runtime/supervise.py --fixture --plant one-act` runs, it exits 0 and prints an
  `ok` line saying the act's named call holds the position's `allow` and `tool` `none`. When
  `python tools/runtime/supervise.py --fixture --plant relaunch-fresh` runs, it exits 0 and prints an `ok` line
  saying the relaunched act's named call holds the first act's `allow`.
  Red when: `allow` is copied on the hosted path alone, or a relaunch drops it.
  cost: about 56 s for the first run (PINNED 2026-12-19).
- **AC8** — When `python tools/runtime/run.py --fixture --plant hosted-act` runs, it exits 0 and prints an `ok`
  line saying the hosted act's named call holds the position's `allow` beside `tool` `Workflow`.
  Red when: the hosted work order loses `allow`, or its `script`.
- **AC9** — When `grep -c "No work order carries" help/runtime.md` runs, it prints 0. When
  `grep -lE "### script|.script. and .allow." help/loop.md help/roles.md help/runtime.md tools/loop/README.md tools/roles/README.md`
  runs, it prints all five paths.
  Red when: a page still says no work order carries the two keys, or one of the five is silent on them.

## 7. Gates

`loop definition` · `loop definition fixtures` · `loop item kind` · `loop composition fixtures` · `loop position fixtures` · `roles catalogue` · `roles render selftest` · `roles adopter self-test` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `runtime selftest` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `recall floor` · `recall floor arms` · `docs` · `help page commands` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/loop/loop_lib.py · covers AC2 · the plants `allow-not-list` and `script-empty`, red while `check_item_declarations` makes neither refusal · none
New arm: tools/roles/adopt-roles.test.sh · covers AC3 AC4 AC5 · arm 35's builder item carries `script` and `allow` and its spec items neither, red while the render's caller pairs five heads · none
New arm: tools/roles/render_agents.py · covers AC4 · arm 25's `FRAME_ORDER` with the two heads after `### allowance`, red while either head has another slot or none · none
New arm: tools/loop/position.py · covers AC6 · the plant `frontier-launch`, red while `derive_frontier` builds its entry from the four keys of today · none
New arm: tools/runtime/supervise.py · covers AC7 · an `allow` in the `one-act` and `relaunch-fresh` positions, red while `write_act_binding` copies it under `hosted` alone · none
New arm: tools/runtime/run.py · covers AC8 · an `allow` in the `hosted-act` position, red while the work order has no `allow` · none

What these gates do not check: that a declared script exists before an act is minted, or that a permission
rule is as narrow as its author meant.

## 8. Open questions

- **F1 — Where do the two blocks sit in the task?** The folded S10 says they render after `### witness` and
  also that both take the frame slot `boundaries`. The frame sorts by slot, so the two cannot both hold.
  (a) The slot: they follow `### allowance`, and the return contract stays last. (b) The end of the task, with
  a new slot after `return`. (b) breaks the frame's rule that the return contract closes the task, which arm
  25 holds. Folded AC11's "ends with" is written here as AC4's order.
  RESOLVED (agent, 2026-12-19, delegated): (a). widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — How do the values reach the named call?** (a) On the position engine's `next` entry, which the
  supervisor and the hosted path already hold. Its row is composed at the build's pin with the build's own
  layers. (b) Through the `declaration` verb, one more process for each launch, over the repository's
  composition and not the build's. (c) By parsing the rendered work order, which the runtime does not render
  and which would make prose a grant.
  RESOLVED (agent, 2026-12-19, delegated): (a). widens: none · relaxes: none
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F3 — Does a supervisor's act also take the item's `script`?** (a) No: it stays headless and its named
  call reads `tool` `none`. (b) Yes: its one named call becomes a Workflow whose args lack `act`, so the hook
  denies it and the act can do nothing.
  RESOLVED (agent, 2026-12-19, delegated): (a). widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

Settled before this unit and carried as they stand, both from spec 7 at commit `1d7a9a1e0`. Its F3: an act's
shell list is an explicit list of permission-rule entries, empty by default. Its F5: `script` and `allow` ride
the work order, rendered from the item's row, and no ask is filed on dBoundRoles.

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1001-adopt-brief:
  spec 1's folded S10 and AC11, scoped to what is not built at ce47cf6a0.

## 10. Reuse audit

The seams extended are `derive_composed_declaration` and `check_item_declarations` in the loop kit, the
schema's `upstream` row as the form for a key no gov row carries, `render_work_order_blocks` and
`FRAME_BLOCK_SLOTS` in the roles kit, `derive_frontier`'s entry, and `write_act_binding`'s work order. The
fixture seams are arm 35 and arm 25 of the roles kit, and the plants each suite already lists. The build's
scout record `2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md` names the loop and roles seams the
folded item rests on. No new module, verb or function is needed.

Recall terms used: `python tools/memory-recall/query.py "where does an act's harness script and shell allow list come from, the work order block or the loop item" --terms "work-order script allow act-binding named-call loop item declaration render_work_order_blocks position next supervisor permission-rule"`
