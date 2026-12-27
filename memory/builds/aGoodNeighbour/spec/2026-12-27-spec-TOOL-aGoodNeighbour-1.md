# TOOL-aGoodNeighbour-1 — an extractor's version is derived from the kit its registry sits in

**Status:** CLOSED · rev-3 · 2026-12-27 · node a · Tier-2 · base ba648934 · streams tooling · closes TOOL-aProppedDoor-14

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aGoodNeighbour-1-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-aGoodNeighbour-1-1-acceptance-ledger.md) | journal | — |
| [2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-1.md](../build/2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-1.md) | deviation | — |
| [2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-2.md](../build/2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-2.md) | deviation | — |
| [2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-3.md](../build/2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-3.md) | deviation | — |
| [2026-12-27-build-TOOL-aGoodNeighbour-1-research-live-versions.md](../build/2026-12-27-build-TOOL-aGoodNeighbour-1-research-live-versions.md) | research | — |
| [2026-12-27-build-TOOL-aGoodNeighbour-1-reuse-scout.md](../build/2026-12-27-build-TOOL-aGoodNeighbour-1-reuse-scout.md) | research | — |
| [2026-12-27-build-TOOL-aGoodNeighbour-1-runlog-8bd4d729.md](../build/2026-12-27-build-TOOL-aGoodNeighbour-1-runlog-8bd4d729.md) | log | — |
| [2026-12-27-build-TOOL-aGoodNeighbour-1-runlog-cf7dde70.md](../build/2026-12-27-build-TOOL-aGoodNeighbour-1-runlog-cf7dde70.md) | log | — |
| [2026-12-28-build-TOOL-aGoodNeighbour-1-flake-1.md](../build/2026-12-28-build-TOOL-aGoodNeighbour-1-flake-1.md) | flake | — |
| [2026-12-28-build-TOOL-aGoodNeighbour-1-flake-2.md](../build/2026-12-28-build-TOOL-aGoodNeighbour-1-flake-2.md) | flake | — |
| [2026-12-28-build-TOOL-aGoodNeighbour-1-leg-tail-1.md](../build/2026-12-28-build-TOOL-aGoodNeighbour-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-10-reuse-scout.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-10-reuse-scout.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-2-orienter.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-2-orienter.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-3-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-3-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-4-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-4-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-5-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-5-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-6-builder.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-6-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-7-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-7-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-8-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-8-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-9-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-9-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-brief.md) | research | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-build-brief.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-build-brief.md) | journal | — |
| [2026-12-27-prompt-TOOL-aGoodNeighbour-1-fold.md](../prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-fold.md) | research | — |
| [2026-12-27-review-TOOL-aGoodNeighbour-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-aGoodNeighbour-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

A worktree's extractor versions come out the same whichever worktree's kit computes them. The collection a build
runs then deletes only rows that no live worktree reads.

## 2. Scope (IN)

- **S1** — A new function in `tools/playbook/tag_index.py`, `resolve_registry_kit`, answers the kit directory a
  registry is run by. That is the registry's own directory where it holds `tag_index.py`, else this file's
  directory, `KIT_DIR`. Observed by AC1 and AC6.
- **S2** — A second new function there, `resolve_memory_tree`, answers the memory-tree directory of a kit directory
  through `resolve_kit_dir`, or refuses with a `TagError`. `load_memory_tree` calls it for `KIT_DIR`, so the lookup
  and its refusal are written once. Observed by AC4 and AC6.
- **S3** — `derive_extractor_versions` walks each closure under the module's own directory and then the memory-tree
  directory of the registry's kit. Another worktree's version is then hashed from that worktree's bytes, in that
  worktree's order. Observed by AC1, AC2, AC5 and AC7.
- **S4** — The fallback of `resolve_extractor_module` takes the module from the registry's kit directory. A
  worktree that holds a kit and lacks a module its registry names is refused by name, and is no longer answered with
  the running kit's copy. Observed by AC4.
- **S5** — A new plant, `neighbour-kit`, in `tools/playbook/gov_tag.py`, with its row in `SELFTEST_ROWS` of
  `tools/playbook/tag_bundle.py`. Each of its worktrees is built by a process that runs that worktree's own copy of
  the kit. Observed by AC1, AC2, AC3 and AC4.
- **S6** — The module docstring of `tools/playbook/tag_index.py` says whose memory-tree directory a version is read
  from, and `tools/playbook/README.md` and `help/tags.md` say that a kit module that cannot be read also stops a
  collection. Observed by AC8.

## 3. Non-goals (OUT)

- A change of `INDEX_SCHEMA`, of the version rule, or of which rows a build stores. `tools/memory-tree/import_walk.py`
  is not edited, and its closure stays hashed in absolute path order.
- A change to when a build collects, to the skip of a worktree that predates the registry, or to the refusals `--gc`
  makes today.
- Protection from a worktree that still runs the old kit. It deletes its neighbours' rows until it carries this.
- Running another worktree's code. This kit applies its own copy of the closure rule, its own registry reader and its
  own conf reader to that worktree's files. A change of one of those rules is not covered.
- A version for a registry whose directory has lost `tag_index.py` itself. It is taken for a fixture's registry and
  answered from this kit, as it is today. No index command can run in such a worktree.
- A new cache, a parallel live read, or any other change to what the live read costs.
- A version edit of the `playbook-render` kit. The lander mints kit versions, in a commit of its own.
- Any collection, reset or vacuum of the live index under `.git/gov/`, and any write in another live worktree.

### Edges

- **consumes-from** external — `derive_closure_version` of `tools/memory-tree/import_walk.py`, whose rule stays as it is.
- **hands-off** external — the ask `TOOL-aProppedDoor-14`, which the main loop closes if its build has landed by then.

## 4. Design

### Evidence

`derive_extractor_versions` takes the memory-tree directory from the module `load_memory_tree` imported, which is the
running kit's, and passes it for every registry
(`tools/playbook/tag_index.py@b32586c182e2290bf483c4dfbdc9b92a3231a433:233`). `read_live_versions` calls it once for
each worktree (`tools/playbook/tag_index.py@b32586c182e2290bf483c4dfbdc9b92a3231a433:1305`). That gives three faults.

1. **The bytes.** The closure of another worktree's module takes memory-tree's modules from the running kit. Where
   the two copies differ, the answer is a version the worktree never stored.
2. **The order.** `derive_closure_version` hashes the closure's files in absolute path order
   (`tools/memory-tree/import_walk.py@c3821cf5d35bd4db1fd415fed09f002c825a7803:95`). Inside one worktree the
   order of the two kit directories is fixed. Across two worktrees the worktrees' names decide it, so equal bytes can
   give another version.
3. **The fallback.** `resolve_extractor_module` answers this kit's own copy of a module the registry's directory
   lacks. That serves a fixture's registry, which sits in a directory with no kit. For another worktree it is a file
   that worktree cannot load.

The record `2026-12-27-build-TOOL-aGoodNeighbour-1-research-live-versions` holds the measurements over the live
worktrees. With today's code, 11 of 21 worktrees were given a wrong version for every extractor. With each
worktree's own memory-tree directory, none was. (PINNED, 2026-12-27)

The order also reaches a worktree's own version. `gov_tag.py` names the registry by the root git prints, spelled
`C:` on this node, while `KIT_DIR` is spelled as the process was started. Started from a path spelled `c:`, today's
code derived another version for all 30 extractors by that root than by `KIT_DIR`, over the same files.
(PINNED, 2026-12-27) One worktree can so store two versions of itself. A prototype of this design gave the `KIT_DIR`
answer by both routes under both spellings.

### The two lookups

```python
def resolve_registry_kit(registry_dir) -> pathlib.Path:
    """The kit directory a registry is run by: its own where it holds `tag_index.py`, else this file's (a fixture's)."""
    own = pathlib.Path(registry_dir)
    return own if (own / "tag_index.py").is_file() else KIT_DIR


def resolve_memory_tree(kit_dir) -> pathlib.Path:
    """The memory-tree directory of the kit at `kit_dir`, through the inline `resolve_kit_dir`, or a TagError."""
    from policy_value import resolve_kit_dir
    try:
        return resolve_kit_dir("memory-tree", "tree_lib.py", kit_dir)
    except LookupError as exc:
        raise TagError(f"the tag index reads blobs through memory-tree's tree_lib.py: {exc}") from None
```

Three callers change, and no signature does:

- `load_memory_tree` takes its directory from `resolve_memory_tree(KIT_DIR)`. It stays cached, and it still puts that
  one directory on `sys.path`.
- `derive_extractor_versions` still calls `load_memory_tree`, so `import_walk` is importable. It then sets `mt` to
  `resolve_memory_tree(resolve_registry_kit(registry_dir))`, once for each call. No other worktree's directory goes
  on `sys.path`, and no other worktree's module is imported.
- `resolve_extractor_module` takes its fallback from `resolve_registry_kit(registry_dir)` in place of this file's
  directory. For a registry with a kit beside it, the fallback and the first choice are then one path. A missing
  module reaches the refusal `derive_extractor_versions` already makes, which names the module.

### Why the order is closed without touching the rule

`resolve_kit_dir` answers a path under the directory it is handed, or under the root above it, and never resolves a
link or respells a prefix (`tools/playbook/policy_value.py@072f8150e34a852862f2e439c8525346b4d0a0d7:40`). The module's
directory and the memory-tree directory then share one spelled prefix. Below a shared prefix the sort reads only the
two kits' paths inside the worktree, and those are the same whoever asks.

One mixed case stays: a fixture's own module beside a registry with no kit, hashed with this kit's memory-tree. It
is as it is today, and no real worktree has that shape.

### Refusals

`read_live_versions` already turns a `TagError` into `worktree <top> cannot be read, so nothing is collected:
<reason>`. A build prints it on stderr after `tag-index — collected nothing:` and answers as usual, and `--gc` exits
2. Two worktrees reach it that did not before: one whose kit finds no memory-tree, and one whose kit lacks a module
its registry names. Both were answered from the running kit, and their rows were deleted. Collection then waits
until that worktree is repaired or removed, which is the rule an unreadable registry has now.

### The plant

`neighbour-kit` starts from the base fixture and adds two linked worktrees, `one` and `two`, and later `three`. Into
each it copies, untracked, the modules a build loads:

- `tag_index.py` and `policy_value.py` of the installed playbook kit
- `tree_lib.py`, `id_grammar.py` and `import_walk.py` of the installed memory-tree kit

They are the shipped files, never stubs, laid out at the fixture's own prefix by `derive_tool_rel`. The playbook files
are found through `KIT_DIR`. The memory-tree files are found in the directory of the module `load_memory_tree` answers,
which `resolve_memory_tree` finds. The plant does not call `resolve_memory_tree` itself: the BASE `tag_index.py` has no
such function, so a staged red over it would stop before step 1. The closure walk skips a module that is not there, as it does one of the
standard library. That keeps the plant quick: a copy of the whole closure made each build several times slower. If
the kit comes to need another module at import, the child process fails and the plant with it.

A build of a worktree is a child process, `<python> -B -X utf8 -c <script>`, which puts that worktree's playbook directory
first on `sys.path`. It imports `tag_index`, derives the context from `KIT_DIR`'s registry, calls `load_index` and
`load_view`, and prints as JSON the blobs parsed, the rows `practice.land` resolves to, and the version map. The parent
reads that and the `collected` lines of stderr. The parent never derives a version for a worktree with its own
imported kit.

Each path handed to a child is spelled as `read_worktree_heads` answers it. On Windows a capital drive letter, or a
shortened temp folder, would put the running kit first whatever the worktrees are called, and step 3 could never red.

An edit is one comment line appended to one module of one worktree. A step first builds the worktree whose rows it
asks after, so an earlier step's loss cannot stand in for its own. A failed step is printed and the plant goes on, as
`dead-on-build` does.

| Step | What moves | What must hold | On the code as it stands |
|---|---|---|---|
| 1 | `one` builds; `two`, its `tree_lib.py` edited, builds and adds versions | the two version maps differ; the next build of `one` parses nothing and `practice.land` answers one row | `one` parses again |
| 2 | `two` is built; `one`, its `fixture_tags.py` edited, builds | the same for `two`. `one` sorts first, so the bytes alone are at fault | `two` parses again |
| 3 | `two` gets the shipped `tree_lib.py` back, so all memory-tree bytes are equal; `one` gets an edited `tag_index.py` and builds; `two`, its `fixture_tags.py` edited, builds | the memory-tree files compare equal and the `tag_index` versions differ; the next build of `one` parses nothing and answers. `two` sorts last, so the order alone is at fault | `one` parses again |
| 4 | `three`, its `tree_lib.py` edited, builds, then is removed and pruned; `two` is built; `one`, its `tree_lib.py` edited, builds | both ledgers held `three`'s citation version, and hold it no more; the next build of `two` parses nothing. `one` sorts first, so with equal memory-tree bytes the code as it stands would hold the step too | `two` parses again |
| 5 | `two` is built and its memory-tree directory renamed; `one` is edited and builds | one `collected nothing` line names `two` and memory-tree; no ledger row is gone; `practice.land` answers | `two`'s rows go, no refusal |
| 6 | the directory is renamed back, `two` is built and its `fixture_tags.py` removed; `one` is edited and builds | one `collected nothing` line names `two` and that module; no ledger row is gone | `two`'s rows go, no refusal |

Two things in the steps are easy to lose:

- In step 3 `one`'s `tag_index.py` must differ. With every byte equal, `two` derives the very version `one` stored,
  and a build always counts its own versions as live, so nothing would be deleted.
- Step 4 asks after the version of `tag_index:extract_citations`. The version of `fixture_tags` that `three` stored
  is also the base worktree's, which is live.

The base worktree holds the registry and no kit, so each child answers it from its own copy, as a fixture's is.

The last line ends `each worktree kept the rows its own kit stores`. The steps ran in a prototype outside the
repository on 2026-12-27: all six failed on the code as it stands and all six held on this design, and step 6 alone
failed with S4 left out. (PINNED, 2026-12-27)

### Inventory

| Name | Kind | Naming cell |
|---|---|---|
| `resolve_registry_kit`, `resolve_memory_tree` | functions | `py.function`, answered OK by `lexicon.py --suggest` |
| `neighbour-kit` | plant | none grades it |

The plant's helpers take their names under the same cell. Every new function carries a docstring.

### Migration

None moves a row. `tag_index.py` is in the closure of the extractors it defines, so its edit gives them a new
version, as every edit of it does. A worktree that takes this unit parses its tree once at that version, and one that
does not take it keeps its version. What does not move is the answer over given bytes, which AC5 observes. A
revert is a checkout.

### Files touched (estimate)

- `tools/playbook/tag_index.py`
- `tools/playbook/gov_tag.py`
- `tools/playbook/tag_bundle.py`
- `tools/playbook/README.md`
- `help/tags.md`
- `memory/map/generated/symbols.json`, regenerated for the new functions

The pass commit also holds the unit's acceptance ledger, its deviation records, and what the pre-commit hook renders
from them and stages: the live index, the build README and this spec's records table. Only the index generator
moves those three.

### Bug classes

- `path-identity-compared-by-its-spelling` — two spellings of one directory give one worktree two versions.
- `consumer-armed-against-a-stub-of-its-producer` — one imported kit for both worktrees proves nothing.
- `staged-break-substitutes-a-synthetic-value` — a version typed into the ledger would pass with the fault in place.
- `staged-break-runs-stale-bytecode` — the plant edits a module and runs it again.
- `fixture-passes-by-finding-nothing` — a build that parses nothing over an empty view would read as held.
- `two-answers-to-one-question` — a second memory-tree lookup beside `load_memory_tree` is what S2 avoids.

### Alternatives rejected

- Hashing the closure by relative path or by module name. It closes the order alone, and it changes the version rule,
  which recall's row digest and the leg readers share.
- Asking each worktree's own kit in a process of its own. It is right by construction, but it runs another
  worktree's code and starts one process for each worktree at every collection.
- Reading live versions from the ledgers or a stored map of each worktree. A worktree that has not built since its
  last edit would have no true entry.
- An added parameter for the memory-tree directory. Every caller hands the registry's directory already.

## 5. Production-readiness checklist

- security: N/A — no new input, grant or egress. Another worktree's files are read and hashed, as today, and none is run.
- perf / scale: one more directory lookup for each worktree of a live read. A neighbour's memory-tree modules are parsed
  at their own path, where the running kit's parse was reused before. The read holds no lock.
- error / empty / loading states: a kit that finds no memory-tree and a missing module each refuse by name, as above.
- observability: the two stderr lines a collection prints today, one of them with two more reasons.
- risks: one broken worktree stops collection for the clone until it is repaired or removed. The line names it.
- testing: the plant ran in about 65 s as a prototype, beside other sessions. (PINNED, 2026-12-27) It runs in the
  pool of `tags bundle selftest`, under that leg's 300 s ceiling, which is not raised. (PINNED, 2026-12-27)
- migration: none, as section 4 says.
- user docs: `help/tags.md` and `tools/playbook/README.md`, as S6 says.

## 6. Acceptance criteria

- **AC1** — When `python tools/playbook/gov_tag.py --fixture --plant neighbour-kit` runs, steps 1 and 2 hold: after a
  build and collection by a worktree with another `tree_lib.py`, the other's next build parses nothing and still
  answers `practice.land`, in both orders. The plant exits 0.
  Red when: `mt` is the running kit's memory-tree directory, as the BASE has it.
- **AC2** — When the `neighbour-kit` plant reaches step 3, with equal memory-tree bytes in both worktrees, the first one's next
  build parses nothing after the second one's collection.
  Red when: the closure mixes one worktree's module path with another's memory-tree path, so the names decide the order.
- **AC3** — When the same plant reaches step 4, both ledgers hold the third worktree's `tag_index:extract_citations`
  version before it is removed, and neither does after the next build that adds one.
  Red when: a version no live worktree derives is counted live, staged by adding every stored pair to the live set.
- **AC4** — When the same plant reaches steps 5 and 6, each build answers and prints one `tag-index — collected nothing:`
  line that names worktree `two`, with memory-tree in the first and `fixture_tags.py` in the second, and no ledger row is gone.
  Red when: the memory-tree lookup or the fallback of `resolve_extractor_module` answers from the running kit.
- **AC5** — When a probe loads the BASE bytes of `tools/playbook/tag_index.py`, read by `git show`, under the
  unit's file path, and both it and the unit's module derive the shipped registry's versions from `KIT_DIR` over the
  same files, the two maps are equal. On Windows the unit's map is also the same by the root git prints, with the
  kit started from a path spelled `c:` and from one spelled `C:`.
  Red when: `resolve_registry_kit` answers another directory for the kit's own registry, or the two paths of a
  closure do not share one prefix.
  fixture: the second half needs a drive letter; node a has one.
- **AC6** — When `python tools/playbook/gov_tag.py --fixture --plant <case>` runs for `two-versions`,
  `served-across`, `helper-edit`, `extractor-edit`, `outside-kit`, `gc-predates`, `dead-on-build`, `held-open` and
  `worktree-spelling`, each exits 0.
  Red when: a registry with no kit beside it no longer falls back to this kit, so the fixtures' versions refuse.
- **AC7** — When `measure.py` of the record `2026-12-27-build-TOOL-aGoodNeighbour-1-research-live-versions` runs from a
  scratch directory over this worktree's `tools/playbook`, it prints `wrong-now 0` for every live worktree it lists.
  Red when: one worktree is still given a version its own kit does not derive, as 11 were at the BASE. (PINNED, 2026-12-27)
  fixture: the node's live worktrees; the script opens no index and writes nothing in them.
  figure: the count is DERIVED at observation time.
- **AC8** — When `grep -c "through this worktree's memory-tree" tools/playbook/tag_index.py` runs, it prints 0. When
  `grep -c "memory-tree kit cannot be found" tools/playbook/README.md help/tags.md` runs, each file counts 1 or more.
  Red when: the docstring keeps the old sentence, or a page leaves out the new refusal.
- **AC9** — When `python tools/playbook/gov_tag.py check` and `python tools/memory-recall/check-recall.py` run on
  the committed unit, each exits 0.
  Red when: the unit's own records cite a tag that does not resolve, or the index does not build at the new versions.
  cost: the first of the two parses the tree once at the new versions.

## 7. Gates

`tags (the resolver's checks)` · `tags bundle selftest` · `recall floor` · `recall floor arms` · `policy fixtures` · `govkit selftest` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `spec tokens (a spec's own names resolve)`

A suite of the line that the node holds as slow runs on the owner's typed opt-in alone.

New arm: tools/playbook/tag_bundle.py · covers AC1 AC2 AC3 AC4 · the `neighbour-kit` row; staged red with the BASE `tag_index.py` under the new plant, which fails every step, with every stored pair added to the live set, which fails step 4, and with S4 left out, which fails step 6 · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-27 · initial draft.
- rev-2 · 2026-12-27 · section 4 folded to what was built at 33033cbcbf: Files touched, by
  `2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-1`, and The plant, by
  `2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-2`.
- rev-3 · 2026-12-27 · section 3, the hand-off of the ask: the status line closes TOOL-aProppedDoor-14, whose build reached
  main before this one. No scope, design or criterion moves.

## 10. Reuse audit

No reuse scout record names this unit, so the probe was made by reading. The seam extended is `resolve_kit_dir`, whose
inline copy in `tools/playbook/policy_value.py` already takes the directory to look from, and which `load_memory_tree`
already calls. It needs only another worktree's kit directory. The rest is in `tools/playbook/tag_index.py`:
`derive_extractor_versions`, `resolve_extractor_module` and the refusal of `read_live_versions`. The plant extends the
fixture of `tools/playbook/gov_tag.py`: `build_tags_fixture`, `run_git`, `write_files`, `LEDGERS`, and the
`check_step` pattern of `dead-on-build`. No standing plant fits as it is, since each derives every worktree's versions with
the one kit it imported.

For the question of which kit directory runs a registry, no existing seam fits. A grep over `tools/` for the callers of
`derive_extractor_versions` and `resolve_extractor_module` found `tag_index.py` and the `arm_extractor` arm of
`instruction_units.py`, whose copied registry has no `tag_index.py` beside it and keeps its fallback.

Recall answered PLAY-dOrderedCharter-51, whose S5 refuses a worktree that cannot be read, PLAY-dOrderedCharter-44,
TOOL-aSharedRows-1, which made builds collect, and TOOL-aPrunedIndex-4, whose skip stays as it is. None of them names
the memory-tree directory as a fault. The docstring of `tag_index.py` states it as a fact, and the measurement
disagrees with the promise beside it.

Recall terms used: tag index extractor version import closure memory-tree directory worktree collect dead versions gc registry resolve_kit_dir path order
