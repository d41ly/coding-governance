# TOOL-dWellOiledMachine-1006 — the breaker's draw: `route-refusal` draws one `re-dispatch` when the returned `breaker` reads `open`

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base ce47cf6a0 · streams tooling · order 93 · closes TOOL-dBoundRoles-75 TOOL-dBoundRoles-113 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1006-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1006-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1006-deviation-1643.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1006-deviation-1643.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1006-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1006-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

An act that the refusal breaker ended costs its build one lap of rework. The driver reads that act's return
through `handoff.py route-refusal`, and that door draws the lap on the build's budget before it prints the
route. Today the door writes nothing, and the return check refuses the breaker's two fields.

This is the folded item S10 of spec 49, with its criterion AC8, read at
`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-49.md@58792193:107`. Spec 49 is
CLOSED and as built without it.

| Part | At base ce47cf6a0 | Here |
|---|---|---|
| the breaker, its return with `breaker` and `count`, and the pack that ends the act | built, TOOL-dWellOiledMachine-49 | — |
| `budget.py draw --build --cause --item` | built, TOOL-dDeclaredLoop-30 | — |
| the door that reads a refused return and prints its route | built, TOOL-dBoundRoles-26 | — |
| the refusal arm admitting the two fields | not built | S1 |
| the draw in the door | not built | S2, S3 |

## 2. Scope (IN)

- **S1** — The refusal arm admits two optional fields.
  - `[return.refusal]` in `tools/roles/role-schema.toml` gains
    `optional = "breaker:open?, count:int?"`, in the grammar a role's own `return` is written in.
  - `tools/roles/roles_lib.py#load_refusal_arm` reads it through `parse_return_template`, so a malformed
    entry is refused as R2, and answers it as `optional`.
  - `tools/roles/roles_lib.py#check_refusal_arm` grades each one that is present through
    `check_return_value`, and an absent one is no defect. `check_return` admits both names and leaves their
    grading to that function. Any other unnamed key is still a defect.
  - `render_refusal_arm` does not name them, since the breaker writes them and no role does. No agent file
    re-renders. Observed by AC1 and AC2.
- **S2** — The draw. `tools/roles/handoff.py` gains `run_breaker_draw(root, marker)`, called by
  `print_refusal_route` for a valid refusal whose `breaker` reads `open`. It runs
  `python <loop kit>/budget.py draw --build <slug> --cause re-dispatch --item <item>` once, as a bounded
  process, with the build and item of the answered work order's marker. The loop kit is found by
  `resolve_kit_dir`. The `refusal —` line prints after it. A return without `breaker` draws nothing.
  Observed by AC3 and AC4.
- **S3** — The refusals and the spent budget. A return that answers no work order, a marker whose build or
  item is `-`, a draw that exits 2 or does not answer, and a loop kit not found each exit 2, naming it, with
  no route printed. A draw that exits 3 is a spent budget: the route is resolved as under `--budget-spent`
  (§8 F1). Observed by AC5 and AC6.
- **S4** — The line's `draw` field says what is left to draw. After the door's own draw it reads
  `draw none · budget drawn`, and over a spent budget `draw none · budget exhausted` (§8 F2). Without
  `breaker` it reads as today. Observed by AC3 and AC6.
- **S5** — The documents. The module text of `tools/roles/handoff.py` names the one draw in its write
  contract. `tools/roles/README.md`, `help/roles.md` and `help/runtime.md` say the door draws. Observed by
  AC7.

## 3. Non-goals (OUT)

- No change to the breaker, its pack, or the return file it writes.
- No new flag. `route-refusal` keeps `--return` and `--budget-spent`.
- No change to the driver's `--dispatch` draw (§8 F3).
- No change to `budget.py`, its causes or its exits.
- No draw for a refusal the breaker did not write.
- No guard against running the door twice over one return. Each run is one draw, as each run of
  `budget.py draw` is.
- No edit to any CLOSED spec (P19). Spec 49's F6 as built says the driver performs the draw. The fold's
  ruling replaces it, and this text is where that stands.

### Edges

- **consumes-from** external — TOOL-dWellOiledMachine-49's typed return, TOOL-dBoundRoles-26's door and TOOL-dDeclaredLoop-30's draw, as built
- **hands-off** external — a supervisor's act whose prompt carries its rendered work order, without which its return has no `answers` for the door to read
- **hands-off** external — TOOL-dBoundRoles-115, which asks to re-word 75's accept line to the driver drawing, and which the fold's ruling leaves with nothing to do

## 4. Design

### What the door meets today

A refused return carrying `"breaker": "open"` and `"count": 3` fails `check_return` twice, each time with "a
field the template does not name" (PINNED 2026-12-19, run in process). `print_refusal_route` grades through
`check_refusal_arm`, which ignores both, and prints a route whose last field names a draw for its caller.

The draw is not reached in production yet, for two reasons.

- The breaker opens only under `GOV_ACT`, which `tools/runtime/act.py` alone sets, on an act it launches. The
  prompt of a supervisor's act is one sentence and no rendered work order, so its return has no `answers`.
- The file the breaker writes has no `answers` either. The breaker holds no build or item, which is why the
  folded text reads them from the work order's marker.

Over such a return the door exits 2 and says the return names no work order it answers. That is a named stop
in place of a free lap. The second edge of §3 is what makes the draw live.

### The order inside the door

```text
read the return ── not a refusal, or a defect ──> exit 1, as today
no breaker ─────────────────────────────────────> the route, as today
breaker open:
  marker, its build and item ── missing ────────> exit 2
  resolve the route         ── a reader refuses > exit 2, nothing drawn
  draw ── exit 0 ──> print the route, draw none · budget drawn
       ── exit 3 ──> resolve the route again with the budget spent, draw none · budget exhausted
       ── other ───> exit 2, naming the budget's own line
```

The route is resolved before the draw. The owner-question reader can refuse, and a lap drawn before that
refusal would be drawn again when the door is run again.

A refusal raises `RolesError`, which the `route-refusal` branch of `main` already turns into exit 2 with a
`handoff: route-refusal:` line on stderr. Standard output stays one line. What `budget.py` prints is relayed
to stderr.

### The bound

`DRAW_BOUND_S = 300`, beside the module's other bounds. On a build with a transition log the draw is a git
commit, and the commit runs the repository's hooks, so the 60 s of `DECLARATION_BOUND_S` is too short. A draw
cut at the bound may have landed. The refusal says so and names `budget.py state --build <slug>` as the read
that settles it.

### Files touched (estimate)

- S1: `tools/roles/role-schema.toml`, `tools/roles/roles_lib.py`
- S2, S3, S4: `tools/roles/handoff.py`
- the arm: `tools/roles/adopt-roles.test.sh`, beside arm 43
- S5: `tools/roles/README.md`, `help/roles.md`, `help/runtime.md`
- the map: `memory/map/generated/symbols.json`, for the new function, re-rendered by the map generator's
  `--write` in the same commit

### What is not re-rendered

- The leg table `tools/gate-legs.json`: no leg is added and no guard changes.
- The kickoff manifest: no file above is on the `watch:` line of `memory/guides/SESSION-KICKOFF.md`, so no
  re-stamp is owed.

Unit 1001 writes `handoff.py`, `roles_lib.py`, the roles README, the adopter suite and the same help pages
before this one. The two touch no function in common.

### Alternatives rejected

- **`breaker` and `count` in the arm's `fields`.** Those are required of every refusal, and they render into
  every agent file.
- **`budget.py` imported in process.** The roles kit reads the loop kit only by running its verbs, as the
  item declaration is read.

## 5. Production-readiness checklist

- security — the build and item come from a marker whose work order is read and matched by
  `read_answered_work_order`, and `budget.py` refuses a value outside its own grammar. No shell is used.
- perf / scale — one process on a breaker return alone, about 2 s in this repository (PINNED 2026-12-19).
- error / empty / loading states — S3 names each, and none of them prints a route.
- observability — the budget gains its own row, with its draw id, and the route line says what was drawn.
- risks — running the door twice draws twice. A draw on a build with a transition log commits that one file
  on the checked-out branch, as every other draw does.
- testing — the criteria in §6 and the arm in §7.
- migration — none. Both fields are optional, and an existing refusal grades as before.
- user docs — S5.

## 6. Acceptance criteria

The four criteria that run the door do so in a scratch clone of this repository under `%TEMP%`, with the
return at `r.json` in its top. The return answers
`memory/builds/dBoundRoles/prompts/2026-11-30-prompt-TOOL-dBoundRoles-110-4-builder.md task-sha=7bce4cfa0d63`,
whose marker names build dBoundRoles and item `item.build.unit-pass`.

- **AC1** — When
  `python -c "import sys, json; sys.path.insert(0, 'tools/roles'); import roles_lib as l; f = lambda **k: [d.split(' ')[0] for d in l.check_return('gov-builder', json.dumps(dict(dict(outcome='refused', rule='a/b', remedy='x', actor='self'), **k)))]; print(f(breaker='open', count=3), f(), f(breaker='shut'), f(count='3'), f(other=1))"`
  runs, it prints `[] [] ['breaker'] ['count'] ['other']`.
  Red when: the arm still refuses the breaker's fields, or admits any value or any key. Before this unit the
  first list reads `['breaker', 'count']`.
- **AC2** — When `git diff --stat ce47cf6a0 -- .claude/agents` runs after the roles render, it lists no file
  changed by this unit. And
  `python -c "import sys; sys.path.insert(0, 'tools/roles'); import roles_lib as l; print('breaker' in l.render_refusal_arm(l.load_refusal_arm()))"`
  prints `False`.
  Red when: the optional fields render into the agent files.
- **AC3** — When `python tools/roles/handoff.py route-refusal --return r.json` runs over the return with
  `"actor": "self"`, `"breaker": "open"` and `"count": 3`, it exits 0 and prints one line opening
  `refusal — self · route retry` and ending `draw none · budget drawn`. And
  `git diff -U0 -- memory/builds/dBoundRoles/RUN.md` shows one added line, holding
  `draw · re-dispatch · item.build.unit-pass`.
  Red when: the door draws nothing, or draws twice.
- **AC4** — When the same command runs over the same return without `breaker` and `count`, the line ends
  `draw re-dispatch` and `memory/builds/dBoundRoles/RUN.md` gains no line.
  Red when: a refusal the breaker did not write draws.
- **AC5** — When the same command runs over the breaker's return with its `answers` taken out, it exits 2, its
  `handoff: route-refusal:` line says the return names no work order it answers, and nothing is printed on
  standard output. With `answers` in place and `tools/loop/budget.py` moved aside, it exits 2 naming the loop
  kit. Neither run changes `memory/builds/dBoundRoles/RUN.md`.
  Red when: a route prints though no lap was drawn.
- **AC6** — When the same command runs over the breaker's return with `"actor": "owner"`, in a clone whose
  budget `python tools/loop/budget.py state --build dBoundRoles` reports as `spent`, it exits 0, its line holds
  `answer choose-ending` and ends `draw none · budget exhausted`, and no draw row is added.
  Red when: a spent budget is read as a refused draw, or the owner route still answers `resolve`.
  fixture: the clone's run-state file with `draw` rows appended up to the total its `state` prints.
- **AC7** — When `grep -c "performs no remedy and writes nothing" tools/roles/handoff.py` runs, it prints 0.
  When `grep -lE "budget drawn" tools/roles/handoff.py tools/roles/README.md help/roles.md help/runtime.md`
  runs, it prints all four paths.
  Red when: a document still says the door writes nothing, or that dispatching again is what draws.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `runtime selftest` · `recall floor` · `recall floor arms` · `python reads (a name never bound, an import outside its guard)` · `codebase-map coverage + freshness` · `docs` · `help page commands` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC3 AC4 AC5 AC6 · a breaker return beside arm 43's plants, the fixture given the loop kit's `budget.py` and a run-state file for build tFix, red while `print_refusal_route` runs no draw, and red again while it draws for a return without `breaker` · none

What these gates do not check: that the driver runs the door once for each return, or that any act's return
reaches the door with its `answers`.

## 8. Open questions

- **F1 — What does the door do when the budget is spent?** The folded text exits 2 on "a refused draw".
  `budget.py` keeps two answers apart: exit 2 is `refused`, and exit 3 is `exhausted`, which writes nothing.
  (a) Exit 3 is the spent budget `--budget-spent` already names, so the route prints under that rule and the
  owner's answer becomes an ending. (b) Exit 3 stops the door with exit 2. Under (b) the refusal has no route
  at the moment the build must choose its ending.
  RESOLVED (agent, 2026-12-19, delegated): (a). widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — What does the route line's `draw` field say after the door has drawn?** Today it names the draw its
  caller is to make. (a) `draw none`, then what the budget answered. (b) The cause, as today. Under (b) a
  driver that follows the line draws a second time, which AC3 refuses.
  RESOLVED (agent, 2026-12-19, delegated): (a). widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — Does the driver's `--dispatch` stop drawing for a unit whose act the breaker ended?** It draws
  `re-dispatch` for a unit dispatched again with no pass commit (`tools/unattended/unattended.sh@4aec3c0958f1:20410`).
  (a) Leave it. A breaker opens only under an act the supervisor launches, and no file under `tools/runtime/`
  runs `--dispatch` outside a test's payload (read 2026-12-19), so no one lap meets both. (b) Have
  `--dispatch` read the door's row and skip its own. (b) is a second mechanism in another kit, for a case
  nothing reaches.
  RESOLVED (agent, 2026-12-19, delegated): (a). widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

Settled before this unit and carried as they stand, from the folded blob's section 8:

- Its F3: no ask. The draw is built in the door, and TOOL-dBoundRoles-75 closes when it lands.
- Its F5, with the pick spec 49 rev-4 recorded: option (a), the arm admits the two fields as optional. The
  fold has this work do it and files no ask, so TOOL-dBoundRoles-113 closes with it.
- Its F6: the door performs the draw, and its module text names it.

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1006-adopt-brief:
  spec 49's folded S10 and AC8, scoped to what is not built at ce47cf6a0.

## 10. Reuse audit

The seams extended are `print_refusal_route` and `resolve_refusal_route`, `load_refusal_arm` and
`check_refusal_arm`, `parse_return_template` as the grammar of the optional fields, and
`check_return_value` as their grader. The bounded call of a loop kit verb has its form in the function that
reads an item's declaration in `tools/roles/handoff.py`, and the draw is `budget.py draw` unchanged. The
fixture is arm 43's. No existing seam fits the call itself: the one other caller of the draw from outside the
loop kit is the driver's shell function `run_budget_draw`, which a Python verb cannot call, found by a search
for `budget.py` and `re-dispatch` over `tools/`.

Recall terms used: `python tools/memory-recall/query.py "who draws on the rework budget when the refusal breaker ends an act" --terms "breaker route-refusal re-dispatch budget draw refusal arm check_return count drawer door dispatch"`
