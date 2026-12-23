# TOOL-dMendedMail-2 — the transition fixture renders its parent's edge region through one complete build dict

**Status:** CLOSED · rev-3 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 2 · ratified 2026-12-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-2-deviation-3.md](../build/2026-12-23-build-TOOL-dMendedMail-2-deviation-3.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-2-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-2-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-2-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-2-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-2-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-2-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-2-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-2-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-2-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-2-6-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

The five transition plants that seed a parent README with its dependents stop raising
`KeyError: 'relations'` before their first move. The renderer
`tools/memory-tree/gen_build_index.py#render_edges` reads `relations` and `relation_types` by
subscript since TOOL-dTotalRecall-6 S7, and the plant's build dict was never given them. One function
in `tools/loop/loop_transition.py` forms that dict, and both of the file's `render_edges` callers use
it, so the key set is typed once.

## 2. Scope (IN)

- **S1** — `tools/loop/loop_transition.py` gains `render_child_edges(children)`. It resolves the
  memory-tree kit by `read_memory_tree("gen_build_index.py")`, imports `render_edges` in its body,
  and returns `render_edges({"children": list(children), "relations": [], "relation_types": []})`,
  that call written on one line. Its docstring names the renderer without a parenthesis. Observed
  by AC2.
- **S2** — `tools/loop/loop_transition.py#write_transition_plant` writes `FX_BUILD`'s README from
  `render_child_edges(sorted(dependents))`, in place of its literal dict that lacks `relations`.
  Observed by AC1.
- **S3** — `tools/loop/loop_transition.py#read_dependents` takes its "Child builds" lead from
  `render_child_edges(["x"])`, in place of its own literal dict. Its comment naming
  TOOL-dWellOiledMachine-58 moves onto `render_child_edges`, the one place the key set now lives.
  Observed by AC2.

## 3. Non-goals (OUT)

- Any change to `tools/memory-tree/gen_build_index.py`. The renderer's contract is the fact this
  unit conforms to, not one it moves.
- The two further defects the five plants meet once past the render, recorded under Open questions
  as F1. They are separate mechanisms in other parts of the fixture.
- The third hand-typed dict, in `tools/runtime/owner_fixture.py` beside its `render_edges` import.
  It already carries `relations` and `relation_types`, it lives in another copy-installed kit, and
  the runtime suites are a non-goal of this build's brief. A factory shared across kits would
  belong in the renderer's own kit, which this unit leaves unchanged.
- The `fy` sender slug of the `acks-` and `mail-` plants, which is TOOL-dMendedMail-1's.
- The `notify-shape` plant. It is a negative control that owes exit 1 and prints it, so nothing in
  it is broken, and TOOL-dMendedMail-11 is WONTDO for that reason.
- A `parents` key in the new dict. `render_edges` derives the "Parent builds" line from `relations`
  and reads no `parents` key, so carrying one would type a fact nothing reads.
- A new suite arm. The `loop transition record` self-test's rows already name all five plants.
- A page under `help/`. The change is internal to a fixture and one reader, and no user-facing
  behaviour moves.

### Edges

- **hands-off** `TOOL-dMendedMail-1` — F1 cause 1, `FX_DEPENDENTS` joining its rename to grammar
  slugs, without which four `notices-` plants read no dependent's mail (its AC24 to AC27).
- **hands-off** `TOOL-dMendedMail-3` — F1 cause 2, the notice plants' session binding before the
  record door, without which each notice post is refused `no-binding` (its AC14 to AC16).

## 4. Design

### Evidence

Read at `e0f261ed`. `tools/loop/loop_transition.py` is blob `548c1061a17c` and
`tools/memory-tree/gen_build_index.py` is blob `e4d9ed8ce0ec`, both unchanged at `e63f57de`.

- `tools/loop/loop_transition.py@548c1061a17c:1468` calls
  `render_edges({"parents": [], "children": sorted(dependents)})` whenever the case has
  dependents. `tools/loop/loop_transition.py@548c1061a17c:1458` gives dependents to `deps-notices`,
  `notices-repeat-key` and every other `notices-` case, so exactly the population's five plants
  reach it.
- `tools/memory-tree/gen_build_index.py@e4d9ed8ce0ec:2781` iterates `build["relations"]`, and
  `tools/memory-tree/gen_build_index.py@e4d9ed8ce0ec:2788` iterates `build["relation_types"]`. The
  renderer reads `known`, `inverses` and `children` through `.get` with defaults, and reads no
  `parents` key: its "Parent builds" line is `relations` filtered to the `after` type.
- `tools/loop/loop_transition.py@548c1061a17c:802` already passes a dict with both keys, the repair
  TOOL-dWellOiledMachine-58 made to `read_dependents`.
- `python tools/loop/loop_transition.py --fixture --plant deps-notices` at `e63f57de` exits 1 and
  prints a traceback ending `KeyError: 'relations'` in `render_edges`, raised from
  `write_transition_plant` before the fixture's first commit. It prints no `loop: recorded` line.

### Mechanism

`render_child_edges` is the seam. It hoists the complete dict `read_dependents` already builds into
one function, and the plant becomes its second caller. The function imports `render_edges` inside
its body after `read_memory_tree("gen_build_index.py")`, as both callers do today, so no module
import moves and the memory-tree kit stays unread until a caller needs it. Afterwards the file holds
one `render_edges(` call, and a key the renderer later reads by subscript is added in one place.

The rendered bytes do not change for `read_dependents`, because its dict already held both keys and
the `parents` key it drops was never read. For the plant, a traceback becomes the region
`gen_build_index.py` renders for a build with no relations and these children: the region markers,
then one `- **Child builds:** ` line linking each dependent.

### What this does not check

- That the plants hold. Past the render they meet the two defects F1 names, so AC1 observes only
  that each plant reaches and records its first move.
- That the fixture's region equals what `gen_build_index.py --write` renders for a real parent. The
  dict carries the children directly, so `derive_relation_inverses` and the `after` relation path
  are exercised by none of the five plants.
- That `tools/runtime/owner_fixture.py`'s copy stays complete. A key the renderer adds later reds
  that fixture separately.
- That a future subscript key in `render_edges` is caught at the merge bar. It reds these plants
  only when the held suite `loop transition record` runs, behind the owner's `slow suites:` line.

### Files touched (estimate)

- `tools/loop/loop_transition.py`
- `memory/map/generated/symbols.json`, regenerated by `gen_map.py --write`, with the one row of
  `render_child_edges`; the pass commit carries it

## 5. Acceptance criteria

- **AC1** — When `python tools/loop/loop_transition.py --fixture --plant <case>` runs alone for each
  `<case>` in `deps-notices`, `notices-two-dependents`, `notices-refused`, `notices-repeat-key` and
  `notices-reposted`, its output carries no `KeyError` and at least one
  `loop: recorded · designing -> building` line. Its exit and its closing verdict are F1's, not
  this criterion's.
  Red when: `write_transition_plant` passes `render_edges` a dict without `relations` or
  `relation_types`, which is the tree at `e63f57de`.
- **AC2** — When `grep -n 'render_edges(' tools/loop/loop_transition.py` runs, it prints exactly
  one line, inside `render_child_edges`, and that line carries both `"relations": []` and
  `"relation_types": []`.
  Red when: a second `render_edges(` call returns to the file, or the one call drops either key.
  At `e63f57de` it prints two lines, and the one at 1468 carries neither key.

## 6. Gates

`memory hygiene` · `lexicon naming predicates` · `line length` · `recall floor` · `recall floor arms`

The guard join over Files touched owes `recall floor` and `recall floor arms`, from the regenerated
`symbols.json` under `memory/`.

The five plants' suite is `loop transition record`, `python tools/loop/loop_transition.py check
--selftest`. It is a slow suite held behind the owner's typed `slow suites:` line, and is named OWED
at the close otherwise. AC1 runs the same plants one at a time and is the pass's observation.

## 7. Open questions

- **F1** — Who carries the two defects the five plants meet once past the render? A scratch probe
  run on node d over `e63f57de`, wrapping `render_edges` to default the two keys, let all five
  reach their first move, and all five then exited 1 and printed MISSED or `not held`.
  - Cause 1: `notices-two-dependents`, `notices-refused`, `notices-repeat-key` and
    `notices-reposted` print `'dA' is neither a build's slug nor a recipient`, and `dB` alike.
    `FX_DEPENDENTS` is `("dA", "dB")` at `tools/loop/loop_transition.py@548c1061a17c:382`, and
    neither matches the slug grammar `python tools/memory-tree/id_grammar.py --print slug-re`
    prints, while `tDep` and `tFix` do. This is the class TOOL-dMendedMail-1 fixes for `fy`, whose
    framing names only `fy`.
  - Cause 2: `deps-notices`, whose dependent `tDep` is a grammar slug, prints
    `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding` on each notice post. The fixture
    posts as `FX_SESSION` with no session binding, and
    `tools/memory-tree/gov_record.py#check_writer_binding` answers `no-binding` to a writer with
    neither a binding nor a node. This is the class TOOL-dMendedMail-3 fixes for the claim
    fixture, whose framing names only `claim.py`. That the other four meet it once cause 1 is
    fixed is UNVERIFIED.
  - Option (a): widen this unit to all three fixes. Rejected by the one-mechanism rule M2.
  - Option (b): fold cause 1 into TOOL-dMendedMail-1's rename population and cause 2 into
    TOOL-dMendedMail-3's door route, each as a further caller of the mechanism it already designs.
  - Option (c): open two new units in this build, one per cause.
  - Recommendation: (b). Each cause is the same mechanism a sibling already designs, in a file one
    of them already edits, and the brief's acceptance asks every plant held by the build's close,
    not by this unit's.

  RESOLVED (agent, 2026-12-23, delegated): (b), by the driver's ruling. TOOL-dMendedMail-1 carries
  cause 1 in its AC24 to AC27, and TOOL-dMendedMail-3 carries cause 2 in its AC14 to AC16.
  options: (b) > (c) · pick: (b) · admitted-by: principle.p18

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §3 §7 · F1 resolved to (b) by the driver's ruling, and the Edges hand off
  cause 1 to TOOL-dMendedMail-1 and cause 2 to TOOL-dMendedMail-3. The `notify-shape` non-goal says
  the plant is a negative control that already holds, in place of handing it to the WONTDO
  TOOL-dMendedMail-11.
- rev-3 · 2026-12-23 · §4 · §6 · folds `2026-12-23-build-TOOL-dMendedMail-2-deviation-3`, Files
  touched naming the regenerated `symbols.json` the pass commit carries and §6 the two legs its guard
  join then owes.
