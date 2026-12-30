# TOOL-aForeignRunner-1 — a cause this clone cannot know is not judged, and is said

**Status:** CLOSED · rev-2 · 2026-12-30 · node a · Tier-2 · base 391f0ab1 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-30-build-TOOL-aForeignRunner-1-1-acceptance-ledger.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-causes.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-causes.md) | research | TOOL-aForeignRunner-2 TOOL-aForeignRunner-3 |
| [2026-12-30-build-TOOL-aForeignRunner-1-deviation-4.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-deviation-4.md) | deviation | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-deviation-5.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-deviation-5.md) | deviation | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-flake-1.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-flake-1.md) | flake | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-flake-2.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-flake-2.md) | flake | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-leg-tail-1.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-red-fix-1.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-red-fix-1.md) | red-fix | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-runlog-72b06bdd.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-runlog-72b06bdd.md) | log | TOOL-aForeignRunner-2 TOOL-aForeignRunner-3 |
| [2026-12-30-build-TOOL-aForeignRunner-1-seen-red.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-seen-red.md) | journal | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-widen-1.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-widen-1.md) | widen | — |
| [2026-12-30-build-TOOL-aForeignRunner-1-widen-4.md](../build/2026-12-30-build-TOOL-aForeignRunner-1-widen-4.md) | widen | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-1-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-2-orienter.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-2-orienter.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-3-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-3-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-4-spec-writer.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-4-spec-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-brief.md) | research | TOOL-aForeignRunner-2 TOOL-aForeignRunner-3 |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-fix-round1.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-fix-round1.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-fold.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-fold.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-spec-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-spec-brief.md) | research | — |
| [2026-12-30-prompt-TOOL-aForeignRunner-1-unit-brief.md](../prompts/2026-12-30-prompt-TOOL-aForeignRunner-1-unit-brief.md) | research | — |
| [2026-12-30-review-TOOL-aForeignRunner-1-diff-review-round1.md](../reviews/2026-12-30-review-TOOL-aForeignRunner-1-diff-review-round1.md) | diff-review | TOOL-aForeignRunner-2 TOOL-aForeignRunner-3 |

<!-- /gen:spec-records -->

## 1. Goal

A build README names the session that opened it. At the base only the clone that held that session could look it up,
and the causes check read "not here" as "absent" in every clone, so CI and every other node were red on it. Since the
merge `caeab0181a` a session also resolves wherever a commit HEAD reaches names it in a `Gov-Session` trailer. An act,
an intake key and a session no such commit names are still held by one clone alone. After this unit a clone that
holds no session binding of the build's node counts and names such a cause as not judged. A clone that does hold one
still reds a cause it cannot find.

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
- **S5** — `check_cause_target` keeps its signature and gives no third answer, so the record door in
  `tools/memory-tree/build_records.py` still refuses a cause it cannot resolve. Observed by AC1 and AC3.
- **S6** — Three plants, `cause-not-local`, `cause-malformed` and `cause-in-trailer`, graded by one
  `check_cause_plant`, and their asserts in `tools/memory-tree/check-memory-hygiene.test.sh`. Observed by AC1, AC2 and
  AC4.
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

One rule serves `intake-key`, `act` and `session`. For a session the red goes on
`, and no commit HEAD reaches names it in a Gov-Session trailer`.

**What resolves a session** is `read_session_ids`: the bindings this clone holds, and each `Gov-Session` trailer of a
commit HEAD reaches, whichever node ran it. A trailer value counts where `SESSION_ID_RE` matches it whole, and the
trailers are read only where a trailer key table registers the key. The trailer read came with the merge `caeab0181a`.
An act and an intake key resolve by what this clone holds alone.

**The build's node** is the first letter of its slug, as `derive_front_matter` in
`tools/memory-tree/gen_build_index.py` derives it. The slug comes from the name the finding carries:
`<memory root>/builds/<slug>/…` for a README or a record, `claims/<slug>` for a claim. Every graded name has one of
those two forms, because `tree_lib.record_paths` admits only paths under `builds/<slug>/`.

**A binding's node** is the value of the first `node:` line in its header, and the header ends at the first blank
line. The orientation card below it repeats other nodes' facts and is never read. The files are
`<git-common-dir>/gov/session-bindings/*.md` whose stem `SESSION_ID_RE` matches. `read_binding_nodes` and
`read_session_ids` take that list from one helper, `read_binding_paths`. A file that cannot be read adds no node, and a
trailer names a session and never a node.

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

Each plant adds a `build-readme` and a `claim` row to the fixture's registry, `root = true` with
`root-until = "2026-01-02"`, so `fRoot`, opened a day earlier, stays a root. Each fixture tree is graded under the
states `CAUSE_STATES` lists, each a state of its own `.git/gov/session-bindings/`:

| State | The one binding's header | Its card line |
|---|---|---|
| `none` | no binding | none |
| `other` | `node: a` | `node: f` |
| `card` | no `node:` line | `node: f` |
| `own` | `node: f` | `node: a` |

The binding is of a session no cause names. It is written with the header `build_header` in
`tools/runtime/session_binding.py` gives it, `session:` first, then a blank line and the card line. Only `card` leaves
the `node:` line out of that header, so a read that runs past the header finds the build's node there.

- `cause-not-local` plants a build `fNative`: a README opened 2026-01-02 whose `caused-by:` is a session id, its one
  spec, and a record caused by its unit. Two records of `fRoot` name an act and an intake key as their cause. A cached
  claim, `claims/fKeyed`, names another intake key as its `content-key:`. Under `none`, `other` and `card` the check
  exits 0, lists the four, counts 4 and finds no orphan. Under `own` it exits 1 with four `causes` lines,
  `0 cause(s) not judged`, and three orphans: the claim is no record, so no orphan stands behind it. The grader also
  calls `check_cause_target` itself under `none` and prints its refusal as the `door` line.
- `cause-malformed` plants one README whose `caused-by:` is `not-an-id` and one with no `caused-by:`. In every state
  both are red and the count is 0.
- `cause-in-trailer` plants the build `fNative` alone. No binding holds the session its README names, and the plant's
  commit names it in a `Gov-Session` trailer. In every state the check exits 0 with a count of 0 and no orphan.

Each run's lines are prefixed `check <state> · `, and one PASS or FAIL line follows, as `check_pinned_plant` prints.
`check_cause_plant` drops the fixture's `_NATIVE_READ` rows between states, so no state answers for another.

### Inventory

`read_binding_paths`, `read_binding_nodes`, `derive_cause_node`, `check_graded_cause` and `check_cause_plant`, each
graded by the `py.function` cell of `.lexicon.conf`. Three plant names. No conf key, no verb and no file.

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
  Before this unit nothing landed past that clone's red either way. A trailer is text: a session id one names resolves
  whether or not that session ever ran.
- perf / scale — one directory read and one short file read per binding, once per run. The merge's trailer read adds
  one `git log` over the commits HEAD reaches, once per run that asks after a session.
- error / empty / loading states — no folder, an empty folder and an unreadable file each give no node, so a native
  cause that does not resolve is not judged there and is named.
- observability — one line per cause and a count that prints at zero.
- risks — a second clone on the build's own node judges as soon as it holds one session, and then reds a cause only
  the first clone holds. The docstring says so under what it does not check. For a session that lasts until a commit
  the second clone reaches names it. The mirror case is a clone whose sessions carry `node: none`, because no fleet tag
  was set: it judges nothing. Comparing the binding's `started-utc` with the README's `opened:` would close the first,
  when a second clone meets it.
- testing — the three plants, and one run in a fresh clone.
- migration — none. No record and no key moves.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/record_causes.py --fixture --plant cause-not-local` runs, it exits 0 and
  prints `fixture cause-not-local · PASS`. Its `check none`, `check other` and `check card` lines each hold four
  `not judged` lines, one per class and one for the claim `claims/fKeyed`,
  `4 cause(s) not judged · this clone holds no session binding of node f` and `0 causeless · 0 orphan(s)`. Its
  `check own` lines hold four `this node holds no` reds, `0 cause(s) not judged` and `4 causeless · 3 orphan(s)`, and
  its `door` line holds `this node holds no session`.
  Red when: a grader calls `check_cause_target` itself, `g["nodes"]` is taken from the card below the header, a claim's
  build is misread, or any binding at all is read as the build's node.
- **AC2** — When the same command runs with `--plant cause-malformed`, it exits 0 and prints
  `fixture cause-malformed · PASS`. In every state the README naming `not-an-id` and the README naming nothing are both
  red, and the count line reads 0.
  Red when: `check_graded_cause` drops its `CAUSE_NATIVES` test, so an id of no class is not judged.
- **AC3** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import record_causes as r; print(r.check_cause_target('.', '00000000-0000-4000-8000-000000000000'))"`
  runs, it prints one line that opens `this node holds no session 00000000-0000-4000-8000-000000000000` and goes on
  `, and no commit HEAD reaches names it in a Gov-Session trailer`. The base prints the opening alone.
  Red when: the third answer is given inside `check_cause_target`, where the door would read it.
- **AC4** — When `record_causes.py --check` runs in a fresh clone of this branch, it exits 0, lists each native cause
  that does not resolve there, a session among them only where neither a binding nor a reachable commit's `Gov-Session`
  trailer names it, and prints `0 causeless · 0 orphan(s)`. In this clone it exits 0 and prints
  `0 cause(s) not judged`. The trailer read is also seen alone: AC1's command with `--plant cause-in-trailer` exits 0
  and prints `fixture cause-in-trailer · PASS`, each state's lines holding
  `0 cause(s) not judged` and `0 causeless · 0 orphan(s)`.
  Red when: a fresh clone reds any README, as it does at the base, this clone stops judging, or `read_session_ids` no
  longer reads the trailers.
  - permission: `--check` is the leg's own command, which a role agent is refused. The main loop runs it in both clones.
  - figure: the number of causes listed is derived at the run. A README whose session a reachable commit names adds none.
- **AC5** — When `grep -c 'not judged' help/runtime.md tools/memory-tree/README.md tools/memory-tree/record_causes.py`
  runs, each file prints 1 or more, where the base prints 0 for each. Read whole, each says which clones judge a
  native cause, what the others print, and that the record door stays strict.
  Red when: a page still says that a cause resolves only where this machine holds it, and stops there.

## 7. Gates

`record causes (causes and orphans over the legacy population)` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC1 AC2 · each grader in turn put back on `check_cause_target`, the `CAUSE_NATIVES` test dropped, the node read past the header, a claim's build misread, and the trailer read cut · the suite's assertion floor, raised by the arms' count

The arms sit beside those of `made-by-not-local` and read each plant's exit code, its PASS line and, by its state's
prefix, a count line; two more read the claim's line under `none` and `own`. The main loop sees them RED at the base,
where the plant names are refused, and GREEN after, by a direct run of the three plant commands. The suite itself waits
for the owner's typed opt-in. `cause-in-trailer` is an arm of the trailer read and observes no fresh clone, so the line
above does not claim AC4.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-30 · initial draft.
- rev-2 · 2026-12-30 · two deviations of the built unit folded into §6, and into each other section they made untrue, by
  `2026-12-30-build-TOOL-aForeignRunner-1-deviation-4` and `2026-12-30-build-TOOL-aForeignRunner-1-deviation-5`: a
  session a reachable commit's `Gov-Session` trailer names resolves in every clone, and the cause plants also grade a
  claim, a binding that names the node in its card alone, and that trailer.

## 10. Reuse audit

The seam is `check_cause_target` and the grading record `g` that `read_grading` in
`tools/memory-tree/record_causes.py` hands to every grader. No reuse scout ran for this unit, so the finding rests on
reading the module whole, its importers and `tools/runtime/session_binding.py`. No existing seam fits the read of a
binding's node: `read_binding` lives in the runtime kit, and this kit imports no sibling kit, which is why
`SESSION_ID_RE` is carried here too. The plants extend `write_fixture`, and their grader takes the shape of
`check_pinned_plant`.

`TOOL-dWellOiledMachine-27` set the drain and the native causes, and `TOOL-dWellOiledMachine-35` the `session` and
`act` classes. At the base both describe their members as this node's or this clone's alone, which is the fact this unit
acts on. `bf20a77b32`, which the merge brought in, widened the `session` class to the sessions reachable commits name.

Recall terms used: caused-by, session, act, intake-key, native, resolver, root-until, drain, record_causes,
node-local, orphan.
