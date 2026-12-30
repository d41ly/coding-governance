# TOOL-aForeignRunner-1 — a cause this clone cannot know is not judged, and is said

**Status:** CLOSED · rev-1 · 2026-12-30 · node a · Tier-2 · base 391f0ab1 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-30-build-TOOL-aForeignRunner-1-1-acceptance-ledger.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-causes.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-causes.md) | research | TOOL-aForeignRunner-2 TOOL-aForeignRunner-3 |
| [2026-12-30-build-TOOL-aForeignRunner-1-deviation-4.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-deviation-4.md) | deviation | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-deviation-5.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-deviation-5.md) | deviation | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-seen-red.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-seen-red.md) | journal | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-widen-1.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-widen-1.md) | widen | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-widen-4.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-widen-4.md) | widen | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-1-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-2-orienter.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-2-orienter.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-brief.md) | research | TOOL-aForeignRunner-2 TOOL-aForeignRunner-3 |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-fix-round1.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-fix-round1.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-fold.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-fold.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-spec-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-spec-brief.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-unit-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-unit-brief.md) | research | — |
| [2026-12-30-review-TOOL-aForeignRunner-1-diff-review-round1.md](../reviews/2026-12-30-review-TOOL-aForeignRunner-1-diff-review-round1.md) | diff-review | TOOL-aForeignRunner-2 TOOL-aForeignRunner-3 |

<!-- /gen:spec-records -->

## 1. Goal

A build README names the session that opened it, and only the clone that held that session can look it up. Today
the causes check reads "not here" as "absent" in every clone, so CI and every other node are red on it. After this
unit a clone that holds no session binding of the build's node counts and names such a cause as not judged. A clone
that does hold one still reds a cause it cannot find.

## 2. Scope (IN)

- **S1** — `read_binding_nodes` in `tools/memory-tree/record_causes.py` returns the `node:` values of the session
  bindings this clone holds. Observed by AC1.
- **S2** — `check_graded_cause` wraps `check_cause_target` for the graders. Where the target is of a `CAUSE_NATIVES`
  class, does not resolve, and no binding here was written on the build's node, it records the target in
  `g["unjudged"]` and returns None. Every other answer is `check_cause_target`'s, word for word. Observed by AC1
  and AC2.
- **S3** — The three graders call it: `check_causes`, `read_drained_roots`, and `check_native_root` inside
  `derive_reached`. An unjudged cause is therefore no `causes` red, and it roots what it caused. Observed by AC1.
- **S4** — `run_check` prints one line per unjudged cause and one count line, which prints at zero too. Observed by
  AC1 and AC2.
- **S5** — `check_cause_target` keeps its signature and its answers, so the record door in
  `tools/memory-tree/build_records.py` still refuses a cause it cannot resolve. Observed by AC1 and AC3.
- **S6** — Two plants, `cause-not-local` and `cause-malformed`, graded by one `check_cause_plant`, and their asserts
  in `tools/memory-tree/check-memory-hygiene.test.sh`. Observed by AC1 and AC2.
- **S7** — The module docstring, `tools/memory-tree/README.md` and `help/runtime.md` state the rule. Observed by AC5.

## 3. Non-goals (OUT)

- No change to `check_act_binding`, which grades `Made-by` through the runtime kit, and no fetch.
- No change to what a record must name. An id no class matches is red everywhere, and so is a README that names no
  cause.
- No change to the leg's registration, to its ceiling or to the workflow file.
- No kit version is raised here. The lander does that at the push.

### Edges

none

## 4. Design

### The rule

| The cause | Clone with a binding of the build's node | Any other clone |
|---|---|---|
| resolves here | green | green |
| a native class matches it, its resolver does not print it | red, `this node holds no <class> <id>` | not judged |
| a family id or record key that does not resolve | red | red |
| no class matches it, or none is named | red | red |

One rule serves `intake-key`, `act` and `session`.

**The build's node** is the first letter of its slug, as `derive_front_matter` in
`tools/memory-tree/gen_build_index.py` derives it. The slug comes from the name the finding carries:
`<memory root>/builds/<slug>/…` for a README or a record, `claims/<slug>` for a claim. Every graded name has one of
those two forms, because `tree_lib.record_paths` admits only paths under `builds/<slug>/`.

**A binding's node** is the value of the first `node:` line in its header, and the header ends at the first blank
line. The orientation card below it repeats other nodes' facts and is never read. The files are the ones
`read_session_ids` lists: `<git-common-dir>/gov/session-bindings/*.md` whose stem `SESSION_ID_RE` matches. Both
functions take that list from one helper, `read_binding_paths`. A file that cannot be read adds no node.

### How the third answer travels

```python
def check_graded_cause(g, name, target) -> str | None:
    why = check_cause_target(g["root"], target, g["keys"], g["ids"])
    if why is None:
        return None
    cls, node = derive_target_class(g["root"], target), derive_cause_node(g, name)
    if cls not in CAUSE_NATIVES or node in g["nodes"]:
        return why
    g["unjudged"][(name, target)] = (cls, node)
    return None
```

- `read_grading` sets `g["nodes"]` and an empty `g["unjudged"]` before it calls `read_drained_roots`, which is the
  first grader to run.
- The graders already read None as "resolves", so `read_rooted_units` keeps the README as a root with no change.
- `check_native_root` takes the record's path beside the target, because the node is the record's build's.
- The door calls `check_cause_target` and holds no `g`, so it cannot meet the third answer.
- The map is keyed by name and target. A cause that both checks ask about is listed once.
- `g["nodes"]` is read once per `read_grading` and never kept in `_NATIVE_READ`, which lives as long as the process.

### What `--check` prints

After the act line and before the findings:

```
record causes: not judged · memory/builds/<slug>/README.md · caused-by session <id>
record causes: <n> cause(s) not judged · this clone holds no session binding of node <x>
```

With several nodes the second line names each, sorted and joined by `, `. At zero it reads
`record causes: 0 cause(s) not judged` and stops there, since no node is missing.

### The plants

Both plants add a `build-readme` row to the fixture's registry, `root = true` with `root-until = "2026-01-02"`, so
`fRoot`, opened a day earlier, stays a root. Each fixture tree is graded under three states of its own
`.git/gov/session-bindings/`: `none`, `other` (one binding, `node: a`) and `own` (one binding, `node: f`, of a session
no cause names). A binding is written with the header `build_header` in `tools/runtime/session_binding.py` gives it,
`session:` first and `node:` among its lines, then a blank line and a card line naming another node.

- `cause-not-local` plants a build `fNative`: a README opened 2026-01-02 whose `caused-by:` is a session id, its one
  spec, and a record caused by its unit. Two records of `fRoot` name an act and an intake key as their cause. Under
  `none` and `other` the check exits 0, lists the three, counts 3 and finds no orphan. Under `own` it exits 1 with
  three `causes` lines in the words of today, `0 cause(s) not judged`, and three orphans. The grader also calls
  `check_cause_target` itself under `none` and prints its refusal as the `door` line.
- `cause-malformed` plants one README whose `caused-by:` is `not-an-id` and one with no `caused-by:`. Under all three
  states both are red and the count is 0.

Each run's lines are prefixed `check <state> · `, and one PASS or FAIL line follows, as `check_pinned_plant` prints.
`check_cause_plant` drops the fixture's `_NATIVE_READ` rows between states, so no state answers for another.

### Inventory

`read_binding_paths`, `read_binding_nodes`, `derive_cause_node`, `check_graded_cause` and `check_cause_plant`, each
graded by the `py.function` cell of `.lexicon.conf`. Two plant names. No conf key, no verb and no file.

### Files touched (estimate)

- `tools/memory-tree/record_causes.py` — the rule, the lines, the plants and the docstring
- `tools/memory-tree/check-memory-hygiene.test.sh` — the asserts and the floor
- `tools/memory-tree/README.md` — the file table's row, the section on causes and its list of plants
- `help/runtime.md` — the paragraph on the interim roots
- `memory/project/shell-role.txt` — the suite's row, raised to its new count through a widen record in this
  build's `build/` folder
- `memory/map/generated/symbols.json` — rendered

The other two units of this build move the last two files as well. Whichever lands later renders and counts again.

### Bug classes

- `fixture-inherits-ambient-machine-state` — this clone holds bindings of node `a`. The plants use node `f` and a
  `.git` of their own, so the operator's bindings cannot answer for them.
- `degradation-known-but-unreported` — a skip nobody prints would hide a dead check, so the count line prints at zero.
- `invariant-held-on-one-admission-path` — three graders ask one question. One left on `check_cause_target` turns a
  green README into orphans.
- `line-claim-matched-over-the-whole-output` — an assert on one state must read that state's prefixed lines.
- `retirement-inventory-misses-readers-by-value` — `tools/runtime/intake.py` reads `check_causes` over a fixture of
  this module, so it runs the new path as well.

### Alternatives rejected

- A tuple or a sentinel out of `check_cause_target` — lost to the door, which would have to refuse a third answer it
  has no use for · `tools/memory-tree/build_records.py`
- The machine's fleet tag as the test, `derive_node_tag` — lost to a fresh clone on the same node, which holds no
  session of it · `memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-1-causes.md`
- Exempting the leg on CI — lost to the build's own rule that no leg is exempted ·
  `memory/builds/aForeignRunner/README.md`

## 5. Production-readiness checklist

- security — no write and no new input. A binding is read as text, and one line of it is compared with one letter.
  A clone with no binding of a build's node accepts a false session id there and says that it did not judge it.
  Before this unit nothing landed past that clone's red either way.
- perf / scale — one directory read and one short file read per binding, once per run.
- error / empty / loading states — no folder, an empty folder and an unreadable file each give no node, so the causes
  that depend on them are not judged and are named.
- observability — one line per cause and a count that prints at zero.
- risks — a second clone on the build's own node judges as soon as it holds one session, and then reds a cause only
  the first clone holds. The docstring says so under what it does not check. The mirror case is a clone whose
  sessions carry `node: none`, because no fleet tag was set: it judges nothing. Comparing the binding's
  `started-utc` with the README's `opened:` would close the first, when a second clone meets it.
- testing — the two plants, and one run in a fresh clone.
- migration — none. No record and no key moves.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/record_causes.py --fixture --plant cause-not-local` runs, it exits 0 and
  prints `fixture cause-not-local · PASS`. Its `check none` and `check other` lines hold three `not judged` lines, one
  per class, `3 cause(s) not judged · this clone holds no session binding of node f` and `0 causeless · 0 orphan(s)`.
  Its `check own` lines hold three `this node holds no` reds, `0 cause(s) not judged` and three orphans, and its `door`
  line holds `this node holds no session`.
  Red when: a grader calls `check_cause_target` itself, `g["nodes"]` is taken from the card below the header, or any
  binding at all is read as the build's node.
- **AC2** — When the same command runs with `--plant cause-malformed`, it exits 0 and prints
  `fixture cause-malformed · PASS`. Under all three states the README naming `not-an-id` and the README naming nothing
  are both red, and the count line reads 0.
  Red when: `check_graded_cause` drops its `CAUSE_NATIVES` test, so an id of no class is not judged.
- **AC3** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import record_causes as r; print(r.check_cause_target('.', '00000000-0000-4000-8000-000000000000'))"`
  runs, it prints `this node holds no session 00000000-0000-4000-8000-000000000000`, as the base does.
  Red when: the third answer is given inside `check_cause_target`, where the door would read it.
- **AC4** — When `record_causes.py --check` runs in a fresh clone of this branch, it exits 0, lists each build README
  whose `caused-by` is a session, and ends `0 causeless · 0 orphan(s)`. In this clone it exits 0 and prints
  `0 cause(s) not judged`.
  Red when: a fresh clone reds any README, as it does at the base, or this clone stops judging.
  - permission: this is the leg's own command, which a role agent is refused. The main loop runs both.
  - figure: the number of READMEs listed is derived at the run. Each build opened since the drain date adds one.
- **AC5** — When `grep -c 'not judged' help/runtime.md tools/memory-tree/README.md tools/memory-tree/record_causes.py`
  runs, each file prints 1 or more, where the base prints 0 for each. Read whole, each says which clones judge a
  native cause, what the others print, and that the record door stays strict.
  Red when: a page still says that a cause resolves only where this machine holds it, and stops there.

## 7. Gates

`record causes (causes and orphans over the legacy population)` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 · each grader in turn put back on `check_cause_target`, the `CAUSE_NATIVES` test dropped, and the node read past the header · the suite's assertion floor, raised by the arms' count

The arms sit beside those of `made-by-not-local` and read each plant's exit code, its PASS line and, by its state's
prefix, the count line. The main loop sees them RED at the base, where the plant names are refused, and GREEN after, by
a direct run of the two plant commands. The suite itself waits for the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-30 · initial draft.

## 10. Reuse audit

The seam is `check_cause_target` and the grading record `g` that `read_grading` in
`tools/memory-tree/record_causes.py` hands to every grader. No reuse scout ran for this unit, so the finding rests on
reading the module whole, its importers and `tools/runtime/session_binding.py`. No existing seam fits the read of a
binding's node: `read_binding` lives in the runtime kit, and this kit imports no sibling kit, which is why
`SESSION_ID_RE` is carried here too. The plants extend `write_fixture`, and their grader takes the shape of
`check_pinned_plant`.

`TOOL-dWellOiledMachine-27` set the drain and the native causes, and `TOOL-dWellOiledMachine-35` the `session` and
`act` classes. Both describe their members as this node's or this clone's alone, which is the fact this unit acts on.

Recall terms used: caused-by, session, act, intake-key, native, resolver, root-until, drain, record_causes,
node-local, orphan.
