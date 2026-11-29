# TOOL-aDeferredReader-1 — reader coverage disposes a graded key with no reader whose every carrying spec is DEFERRED

**Status:** INPROGRESS · rev-6 · 2026-11-30 · node a · Tier-2 · base 9dcc07a9 · streams tooling · order 1 · ratified 2026-11-28

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-28-build-TOOL-aDeferredReader-1-1-acceptance-ledger.md](../build/2026-11-28-build-TOOL-aDeferredReader-1-1-acceptance-ledger.md) | journal | — |
| [2026-11-29-build-TOOL-aDeferredReader-1-agent-ledger.md](../build/2026-11-29-build-TOOL-aDeferredReader-1-agent-ledger.md) | log | TOOL-aDeferredReader-2 TOOL-aDeferredReader-3 |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-1-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-1-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-10-builder.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-10-builder.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-11-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-11-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-2-builder.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-2-builder.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-3-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-3-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-4-builder.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-4-builder.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-5-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-5-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-6-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-6-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-7-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-7-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-8-builder.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-8-builder.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-9-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-9-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-brief.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-brief.md) | research | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-revision-2.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-revision-2.md) | research | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-revision-3.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-revision-3.md) | research | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-revision-4.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-revision-4.md) | research | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-revision-5.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-revision-5.md) | research | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-1-revision.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-1-revision.md) | research | — |
| [2026-11-30-prompt-TOOL-aDeferredReader-1-revision-6.md](../prompts/2026-11-30-prompt-TOOL-aDeferredReader-1-revision-6.md) | research | — |
| [2026-11-28-review-TOOL-aDeferredReader-1-diff-review-round1.md](../reviews/2026-11-28-review-TOOL-aDeferredReader-1-diff-review-round1.md) | diff-review | — |
| [2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3.md](../reviews/2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3.md) | diff-review | TOOL-aDeferredReader-2 TOOL-aDeferredReader-3 |

<!-- /gen:spec-records -->

## 1. Goal

The `policy check` leg is red on `origin/main` at `9dcc07a99`. Its arm `arm_reader_coverage` finds no
reader for `help.atlas`, `memory.map-budget` and `memory.map-overflow`. Their owner, dTotalRecall, has
landed, and the specs that carry these keys are DEFERRED. After this unit, a graded key with no reader
and no `unscanned-readers.txt` row becomes a disposition instead of a finding when two things hold:
tracked specs of its owner build carry it as `**Carries:** node:policy-key.<key>`, and every one of
those specs reads DEFERRED in the working tree. The check prints one line naming those specs after the
summary line. The finding comes back as soon as any carrying spec has another status.

## 2. Scope (IN)

- **S1** — `tools/policy/check_policy.py#check_reader_coverage` gains the disposition. Today a graded,
  unread and undeclared key appends `<said> has no reader` (`tools/policy/check_policy.py@8874852d:1005`).
  After this unit, that branch first asks `read_key_carriers` for the owner's carriers of the key. The
  key is disposed when at least one spec carries it and every carrier's token is `DEFERRED`. It is a
  finding, with today's text byte for byte, when no spec carries it or any carrier has another token.
  The disposed key appends this line to the existing `disposed` list, so it prints after the summary
  line in catalogue row order:
  `reader coverage: <key> (owner <owner>) has no reader, and every spec carrying it is DEFERRED: <paths>`.
  `<paths>` is the carriers' repository-relative POSIX paths, sorted and joined by `, `. The function's
  docstring and the module docstring's `arm_reader_coverage` paragraph
  (`tools/policy/check_policy.py@8874852d:20`) gain one sentence each on the disposition. Observed by
  AC1, AC2 and AC3.
- **S2** — The read the disposition rests on is new and lives in `tools/policy/check_policy.py`:
  - `read_key_carriers(repo, owner, kit)` returns `{key: {path: token}}` for the tracked spec files of
    `<memory root>/builds/<owner>/spec/` as they stand in the working tree.
  - `read_spec_token(tree_lib, text)` is extracted from the token read at
    `tools/policy/check_policy.py@8874852d:828`. `derive_landed_builds` then calls it, and its behaviour
    does not change.
  - `load_or_refuse(load, kit)` is extracted from `load_tree_lib_or_refuse`. `load_tree_lib_or_refuse`
    then calls it, and the refusal text does not change.
  - The constant `CARRIED_KEY_NODE = "policy-key"` names the node namespace.

  Section 4 gives the shapes. Observed by AC1, AC2, AC3 and AC4.
- **S3** — The fixture grows one case and three supporting changes:
  - A new case, `reader-coverage-deferred`, has three sub-cases built on `build_carried_repo`'s
    `carried-landed` repository: `carrier-deferred`, `carrier-inprogress` and `carrier-mixed`. It is
    registered in `CASES` after `reader-coverage-carried`
    (`tools/policy/check_policy.py@8874852d:7159`).
  - `build_carried_repo` gains two keyword arguments, `carries` and `in_tree`.
  - `build_carried_repo`'s kit copy becomes one that a case run alone resolves from. Beside
    `tree_lib.py` and each of `RUN_READER_MODULES`, it also copies each file of `LEGACY_FACTORY`
    (`tools/policy/check_policy.py@8874852d:3729`) and `id_grammar.py`. Before it copies, it evicts
    each copied module from `sys.modules`, so the sub-case's next import reads this copy.
    `kit-modules-absent` still copies `tree_lib.py` alone. `RUN_READER_MODULES` and the refusal of
    `load_run_readers` do not change. Section 4, "The kit copy", gives the evidence.
  - `build_reader_coverage_repo` copies `design_lib.py` beside `tree_lib.py` wherever it copies
    `tree_lib.py`.
  - The module docstring's `reader-coverage` fixture paragraph
    (`tools/policy/check_policy.py@8874852d:149`) names the new case.

  Observed by AC3 and AC4.
- **S4** — The section `## Every key whose build has landed has a reader` of `help/policy.md`
  (`help/policy.md@4e3712b6:287`) gains a bullet after `**A declared key**`. It names the disposition,
  shows its printed line in a bare fence, says that the carriers are read from the working tree, and
  says what brings the finding back. The `**To clear it,**` bullet gains the deferred spec as a state
  that already clears it. Observed by AC5.
- **S5** — `tools/policy/README.md` changes in two places:
  - The `arm_reader_coverage` row of the `## The arms` table (`tools/policy/README.md@c8887f40:558`),
    whose columns are `| Arm | Reads | Finds |`. Its `Reads` cell gains the carrier read: for an owner
    with an unread, undeclared key, the status headers and `**Carries:** node:policy-key.<key>` lines
    of its tracked specs in the working tree, read with the memory-tree kit's `design_lib`
    (`read_key_carriers`). Its `Finds` cell narrows the no-reader finding to a key that no tracked spec
    of its owner carries, or that has a carrier whose status is not `DEFERRED`. It also says that a key
    whose every carrier is `DEFERRED` prints a disposition line holding `every spec carrying it is
    DEFERRED`, not a finding.
  - The declared-disposition paragraph (`tools/policy/README.md@c8887f40:636`) gains one paragraph on
    the deferred disposition.

  The `arm_reader_coverage` row of `## Each arm in an adopter` (`tools/policy/README.md@c8887f40:964`)
  does not change. Its cells are `In an adopter it grades` and `When its subject is absent`. The
  disposition changes neither. The graded population is still each key whose owner build has landed
  in the target, because the disposition only acts on a key that is already graded. The absent
  subject is still announced `not graded`: an owner folder the target lacks never lands, so no
  carrier is ever read. A `design_lib` that does not resolve is the memory-tree kit not resolving,
  which the row's last clause already names as a finding. Observed by AC5.

## 3. Non-goals (OUT)

- Building `gov_map.py` or `gen_atlas.py`, or editing any dTotalRecall spec in the tracked tree.
- Editing `tools/policy/catalogue.toml`, `tools/policy/presets.toml`, `tools/policy/unsummarised-keys.txt`
  or `tools/policy/unscanned-readers.txt`.
- Changing how landed owners or the landed revision are derived. `derive_landed_builds` keeps its two
  halves and its reads at L. The only edit to it is the call to the extracted `read_spec_token`, which
  is the same expression.
- Any other arm, and the text of the existing `has no reader` finding.
- Carriers in builds other than the key's catalogue owner. The owner is the build the catalogue row
  names, so only that build's folder is read.
- Grading the binding grammar. A malformed `**Carries:**` line is check 29's and the spec-token
  checker's to red. Here it carries nothing, so the key stays a finding.
- `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`, which other sessions are landing.
- Observing that `kit-root-threaded` holds in the full fixture run. In that run the earlier
  `reader-coverage` case calls `load_tree_lib()` (`tools/policy/check_policy.py@8874852d:4085`), which
  puts the real memory-tree kit on `sys.path` and its modules in `sys.modules`. So at `9dcc07a99`,
  `kit-root-threaded`'s check that the modules resolve from the kit copy alone is partly bypassed:
  `load_run_readers` imports from `sys.modules` (`tools/policy/check_policy.py@8874852d:716`). The
  copy in S3 alone does not close that bypass. S3's `sys.modules` eviction should close it, but the
  full run is the `policy fixtures` suite, so no acceptance criterion here observes it. A follow-up
  unit that observes it is its own unit.

### Edges

- **hands-off** external — the `kit-root-threaded` bypass in a full fixture run, as the non-goal
  above states. A follow-up unit observes it. Until it lands, nothing but the `policy fixtures` leg
  runs that sub-case on the full run's import path.

- **hands-off** external — TOOL-dTotalRecall-14 builds `gov_map.py`, the reader of `memory.map-budget`
  and `memory.map-overflow`, and TOOL-dTotalRecall-26 builds `gen_atlas.py`, the reader of `help.atlas`.
  When either spec leaves DEFERRED, this disposition stops covering its keys. The key then reds until
  the reader lands in the same change.

## 4. Design

### The disposition branch

`check_reader_coverage` keeps its loop over `graded` and its one `disposed` list. Only the
`key not in declared and not read` branch changes:

```python
carriers = {}  # owner -> {key: {path: token}}, read on the owner's first unread key
...
if key not in declared:
    if not read:
        if owner not in carriers:
            carriers[owner] = read_key_carriers(repo, owner, kit)
        held = carriers[owner].get(key, {})
        if held and all(t == "DEFERRED" for t in held.values()):
            disposed.append(f"reader coverage: {key} (owner {owner}) has no reader, and every spec "
                            f"carrying it is DEFERRED: {', '.join(sorted(held))}")
        else:
            findings.append(f"{said} has no reader")
    continue
```

The carriers are read inside the loop, memoised per owner, so findings keep their order relative to
the declared-row findings. An owner with no unread key is never read. That covers every adopter and
every fixture whose keys are all read. The token compared is the literal `DEFERRED`, the spec
vocabulary's parked state (`memory/TEMPLATE-SPEC.md`, the status header section). It is not
`tree_lib.TERMINAL`, which holds `CLOSED` and `WONTDO`. So a carrier that is `CLOSED`, `WONTDO`,
`INPROGRESS`, `SPECCED`, `OPEN` or `BLOCKED`, or whose header does not parse (token `None`), keeps the
key a finding. That is deny by default.

### The carrier read

```python
CARRIED_KEY_NODE = "policy-key"  # the design view's node namespace for a catalogue key

def read_key_carriers(repo, owner, kit=KIT):
    """-> {key: {path: token}} over the tracked spec files of the owner's spec folder, read from disk."""
```

The steps:

1. It loads `tree_lib` and `design_lib` once per call. It uses `load_or_refuse(load_tree_lib, kit)` and
   `load_or_refuse(policy.load_design_lib, kit)`. `policy.load_design_lib` is at
   `tools/policy/policy.py#load_design_lib`, and it resolves from `kit` as `load_tree_lib` does.
2. The memory root is `read_memory_root(repo)`, the working-tree conf read that
   `derive_scanned_files` already uses (`tools/policy/check_policy.py#read_memory_root`).
3. The paths come from
   `read_git_or_refuse(repo, "--literal-pathspecs", "ls-files", "-z", "--", f"{root}/builds/{owner}/spec/")`.
   They are kept where `design_lib.build_spec_file_re(root).fullmatch(p)` holds, which is
   `tools/memory-tree/design_lib.py#build_spec_file_re`, the one predicate of what a spec file is. So
   only tracked specs count, at any depth, as the reader scan counts only tracked code.
4. Each text is `Path(repo, p).read_text(encoding="utf-8", errors="replace")`. An `OSError` skips the
   file, so a tracked spec deleted in the working tree carries nothing.
5. The token is `read_spec_token(tree_lib, text)`.
6. The bindings are `design_lib.parse_binding_lines(text, p, strict=False)`
   (`tools/memory-tree/design_lib.py#parse_binding_lines`). Each binding whose `kind` is `carries`
   and whose `node` starts with `CARRIED_KEY_NODE + "."` yields the key after that prefix. That key is
   compared with catalogue names exactly. `strict=False` passes a malformed line over instead of
   refusing the arm. `parse_binding_lines` walks `tree_lib.unfenced_lines`, so a fenced example is
   never a carrier.

`design_lib.CARRY` (`tools/memory-tree/design_lib.py@0a82987f:121`) parses
`**Carries:** node:policy-key.help.atlas` as namespace `policy-key` and key `help.atlas`.
`parse_binding_lines` joins them into `node = "policy-key.help.atlas"`
(`tools/memory-tree/design_lib.py@0a82987f:415`). The namespace is gov's: `policy-key` is a member of
`OWNED` in the `DESIGN_NODES` deriver
(`memory/builds/dClosedLoop/build/2026-10-17-build-PLAY-dClosedLoop-1-map.py@5a22e55f:43`). If it is
renamed there, this read finds no carrier and the three keys red again. That fails closed.

### The two extractions

```python
def read_spec_token(tree_lib, text):
    """The token of the first line of `text` that tree_lib's HDR_RE matches, else None."""
    return next((m["token"] for m in map(tree_lib.HDR_RE.match, text.split("\n")) if m), None)

def load_or_refuse(load, kit=KIT):
    """`load(kit)`, a LookupError or ImportError the Refusal load_tree_lib_or_refuse raises today."""
```

`derive_landed_builds` keeps its token list and calls the helper:
`tokens = [read_spec_token(tree_lib, texts[(sha, p)] or "") for p in mine]`. That is the expression at
`tools/policy/check_policy.py@8874852d:828`, moved. `load_tree_lib_or_refuse(kit)` becomes
`return load_or_refuse(load_tree_lib, kit)`, which keeps the text
`requires memory-tree, which does not resolve: <exc>` (`tools/policy/check_policy.py@8874852d:700`).
`load_run_readers` is not touched: it checks files before importing, which is a different body.

### The fixture

Constants:

- `RC_CARRIES = "**Carries:** node:policy-key.fixture.planted\n"` spells the literal. It is
  deliberately not built from `CARRIED_KEY_NODE`, so a renamed constant reds the fixture instead of
  moving it with the code.
- `RC_DEFERRED` maps each sub-case to `(units carrying, unit 2's working-tree token or None, disposed)`:

```python
RC_DEFERRED = {"carrier-deferred": ((2,), None, True),
               "carrier-inprogress": ((2,), "INPROGRESS", False),
               "carrier-mixed": ((1, 2), None, False)}
```

`build_carried_repo(t, case, carries=(), in_tree=None)` works as follows:

- On the `run` branch, each unit in `carries` gets its header written as `RC_UNIT_HEADER.format(n, token)`
  plus `RC_CARRIES`. In `carried-landed`, unit 1's token is `CLOSED` and unit 2's is `DEFERRED`.
- After the push to the bare remote, when `in_tree` is given, unit 2's spec is rewritten in the working
  tree with that token, the `RC_CARRIES` line kept. The landed revision L therefore still carries
  `DEFERRED`, and the owner stays landed by half 2. This is the shape of AC2's scratch edit.
- With both arguments at their defaults, every existing sub-case builds byte for byte what it builds
  today.

`run_reader_deferred(name)` builds one repository per sub-case with
`build_carried_repo(t, "carried-landed", carries=..., in_tree=...)`. It runs `check_reader_coverage`
under `redirect_stdout` and prints `case <sub-case>: red|green` through `print_checks`. A sub-case
holds under these conditions:

- In every sub-case, `n == 1`.
- For `disposed`: there is no finding, and stdout holds
  `reader coverage: fixture.planted (owner bPlanted) has no reader, and every spec carrying it is DEFERRED: memory/builds/bPlanted/spec/2026-10-23-spec-TOOL-bPlanted-2.md`.
- Otherwise: there is exactly one finding, it holds `: fixture.planted (owner bPlanted, landed at ` and
  ends `has no reader`, and stdout holds no `every spec carrying it is DEFERRED`.

`carrier-mixed` is the sub-case that separates `all` from `any`. `carrier-inprogress` separates
reading the token from ignoring it. The existing `reader-coverage-carried` sub-case `carried-landed`
stays the no-carrier observation: unit 2 is DEFERRED with no `**Carries:**` line, and it must still red.

`build_reader_coverage_repo` copies `design_lib.py` beside `tree_lib.py` under its `tree_lib` flag
(`tools/policy/check_policy.py@8874852d:4084`). Without it, each red case of `RC_CASES` and
`RD_CASES`, and `reader-coverage-relocated`'s present scenario, would refuse at the `design_lib` load.
The absent scenario still refuses at `tree_lib`, as today. `build_carried_repo` already copies
`design_lib.py` through `RUN_READER_MODULES` (`tools/policy/check_policy.py@8874852d:688`).

### The kit copy

At `9dcc07a99`, `build_carried_repo` copies `tree_lib.py` and the four `RUN_READER_MODULES`
(`tools/policy/check_policy.py@8874852d:4245`). Run alone, a case built on that copy fails. Three
faults stack up. Each is measured by running `--fixture reader-coverage-carried` alone, the last two
on a scratch worktree of `9dcc07a99` with the copy loop patched (PINNED, 2026-11-28):

1. `gen_build_index` imports `legacy_ledger` at load
   (`tools/memory-tree/gen_build_index.py@4925052b:518`), and `legacy_ledger` imports `backlog` and
   `coverage_join` at load (`tools/memory-tree/legacy_ledger.py@af0f4873:33`). Unpatched, the run
   reports 9 `WRONG`, each `No module named 'legacy_ledger'` (the main loop's run recorded in
   `2026-11-28-prompt-TOOL-aDeferredReader-1-revision-2`).
2. `gen_build_index` also calls `backlog.load_id_grammar()` at load
   (`tools/memory-tree/gen_build_index.py@4925052b:4426`), which imports the sibling `id_grammar`
   (`tools/memory-tree/backlog.py@c482c3c2:129`). With `legacy_ledger.py` and `coverage_join.py`
   added, the run still reports 9 `WRONG`, each `No module named 'id_grammar'`.
3. Each sub-case deletes its repository when it ends (`tools/policy/check_policy.py@8874852d:4296`),
   but `load_run_readers` imports from `sys.modules`. So from the second sub-case on, the modules are
   the first sub-case's copy. `id_grammar.repo_root` finds its root from its own file's location
   (`tools/memory-tree/id_grammar.py@d5560e1d:56`), and that location is now deleted. With
   `id_grammar.py` added too, a later sub-case raises
   `id_grammar.ConfError: memory-recall: <deleted copy>/tools/memory-tree is not inside a git repository`
   (`tools/memory-tree/id_grammar.py@d5560e1d:82`). That is not a `policy.Refusal`, so the run stops
   with no case line.

With all three files copied, and the copied modules evicted from `sys.modules` before each sub-case,
the run exits 0. It prints its 10 case lines, holds no `WRONG`, and its `guard-trace` reports 9
source reads and nothing set aside. It took 4 minutes.

So the copy loop reads, in shape:

```python
modules = ("tree_lib", *(() if case == "kit-modules-absent" else
                         (*RUN_READER_MODULES, *(f.removesuffix(".py") for f in LEGACY_FACTORY), "id_grammar")))
for module in dict.fromkeys(modules):
    sys.modules.pop(module, None)  # the next import in this sub-case reads this copy
    shutil.copyfile(lib / f"{module}.py", kit.parent / lib.name / f"{module}.py")
```

`dict.fromkeys` keeps one `backlog`, which `LEGACY_FACTORY` and `RUN_READER_MODULES` both name.
`id_grammar` is spelled literally: it is the one module the copy needs that no existing constant
names. The eviction is not undone when the sub-case ends. A case after it imports again from
`sys.path`, where the deleted copies no longer resolve and the real kit's directory does. The
`policy fixtures` leg is where that full run is observed.

### Inventory

| Minted | Kind | Cell |
|---|---|---|
| `read_key_carriers` | function, `tools/policy/check_policy.py` | `py.function`, lexicon `OK` (2026-11-28) |
| `read_spec_token` | function, same file | `py.function`, lexicon `OK` (2026-11-28) |
| `load_or_refuse` | function, same file | `py.function`, lexicon `OK` (2026-11-28) |
| `run_reader_deferred` | function, same file | `py.function`, lexicon `OK` (2026-11-28) |
| `CARRIED_KEY_NODE`, `RC_CARRIES`, `RC_DEFERRED` | module constants | no declared cell (`py.constant` is undeclared) |
| `reader-coverage-deferred` | fixture case name | none |

### Migration

N/A — nothing is stored. The disposition is derived on every run.

### Rollout

The change lands as one commit on the unit's branch. No switch is needed, because the arm already
grades these keys and the change only turns three of today's findings into printed dispositions. It
cannot add a finding: no key that passes today can red after it. The commit also carries the symbol
map regenerated by `python tools/codebase-map/gen_map.py --write`, because the new functions make the
committed `memory/map/generated/symbols.json` stale.

### Files touched (estimate)

- `tools/policy/check_policy.py`
- `help/policy.md`
- `tools/policy/README.md`
- `memory/map/generated/symbols.json`, regenerated as Rollout states

### Alternatives rejected

- **Reading carriers at the landed revision L.** This matches `derive_landed_builds`, but the owner
  confirmed the working-tree read in the brief. With L, AC2's scratch edit could not bring the finding
  back. A branch that moves a carrier out of DEFERRED would then red only after it lands.
- **Naming carriers by unit id.** That needs the working-tree conf's `FAMILIES` and `parse_spec_h1`.
  The path needs neither, and it matches the existing disposition's `at <path>`.
- **`parse_binding_lines(strict=True)`.** A single malformed binding anywhere in the owner's folder
  would refuse the whole arm. That would turn a grammar slip into a reader-coverage refusal, which
  other gates already grade.
- **Sub-cases inside `RC_CARRIED`.** Its value is a count, and its judge reds every graded case without
  a finding (`tools/policy/check_policy.py@8874852d:4286`). Widening that judge would touch ten
  passing sub-cases. A separate case reuses the builder and leaves that judge alone.
- **A `landed=` override in the fixture.** `check_reader_coverage` accepts one, but the fixture would
  then skip the half-2 landing that dTotalRecall actually took.

## 5. Production-readiness checklist

- security: N/A. There is no new write path or input surface. Every new read is a tracked file under
  the memory root, through `--literal-pathspecs`, and the owner slug comes from the shipped catalogue.
- perf / scale: one `ls-files` and one read pass per owner that has an unread, undeclared key. On the
  tree that is dTotalRecall's 103 tracked specs, 3.3 MB (PINNED, `git ls-files` and `du`, 2026-11-28).
  The leg's ceiling of 120 s is unchanged (DERIVED from `tools/gate-legs.json@260c23c1:1600`).
- error / empty / loading states: no carrier, a header that does not parse, and a missing file each
  leave the finding. A `design_lib` that does not resolve, or a failed `ls-files`, is the one Refusal
  finding through `arm_reader_coverage`'s existing `except policy.Refusal`.
- observability: each disposed key prints one line after the summary line, so the disposition can be
  seen on every run.
- risks: a DEFERRED spec can now hide a missing reader indefinitely. The line printed on every run is
  the counterweight. So is the finding coming back as soon as the spec moves, which happens on the
  branch that moves it, because the read is the working tree.
- testing: `reader-coverage-deferred`'s three sub-cases and the unchanged `reader-coverage*` cases,
  each run alone and graded by its exit, and AC1 and AC2 over the real tree. S3's `sys.modules`
  eviction changes the full fixture run's import state for every case from `reader-coverage-carried`
  on. No acceptance criterion observes that run, because it is the `policy fixtures` suite, so that
  leg in §7 is where a fault from the eviction would show.
- migration: N/A. Nothing is stored.
- user docs: `help/policy.md`'s reader-coverage section, as S4 states.

## 6. Acceptance criteria

- **AC1** — Run `python tools/policy/check_policy.py` on the built tree. Run the `9dcc07a99` checker
  as `python <scratch>/base/tools/policy/check_policy.py --repo <scratch>/base` from a
  `git worktree add <scratch>/base 9dcc07a99`. Compare the two outputs with `diff`. Both runs read the
  same `origin/main`. The built run exits 0. The diff shows exactly three changes:
  - the `policy-check: arm_reader_coverage ·` line's leading `3 finding(s)` reads `0 finding(s)`;
  - the three `  reader coverage: <key> (owner dTotalRecall, landed at <rev8>) has no reader` lines,
    for `help.atlas`, `memory.map-budget` and `memory.map-overflow`, are gone;
  - three `reader coverage: <key> (owner dTotalRecall) has no reader, and every spec carrying it is DEFERRED: <path>`
    lines are added after the `reader coverage: graded` summary line, in catalogue order.
    `help.atlas` names `memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-26.md`, and
    the other two name `memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-14.md`.

  Every other line, including the summary's graded count and its landed owners, is byte-equal.
  Red when: any of the three still reds, a fourth line moves, the landed owners change, or a path is
  not the carrier's.
  fixture: the live tree. The three keys and their carriers are PINNED by
  `grep -rn "node:policy-key\." memory/builds/dTotalRecall/spec/` (2026-11-28). The count of three
  findings at `9dcc07a99` is the brief's.
- **AC2** — Make a scratch worktree of the built commit, `git worktree add <scratch>/tree <built sha>`.
  Change the status token of
  `<scratch>/tree/memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-26.md` from
  `DEFERRED` to `INPROGRESS` in the working tree, uncommitted. Then
  `python <scratch>/tree/tools/policy/check_policy.py --repo <scratch>/tree` exits 1. It prints
  `  reader coverage: help.atlas (owner dTotalRecall, landed at <rev8>) has no reader`, byte-equal to
  the `9dcc07a99` line. It prints no `help.atlas` disposition line, and it still prints the two
  TOOL-dTotalRecall-14 disposition lines.
  Red when: the token is ignored, the carriers are read at L instead of the working tree, or
  `memory.map-budget` and `memory.map-overflow` red with it.
- **AC3** — `python tools/policy/check_policy.py --fixture reader-coverage-deferred > <scratch>/deferred.out`
  exits 0. `grep -c WRONG <scratch>/deferred.out` prints `0`.
  `grep "^policy-fixture: reader-coverage-deferred · " <scratch>/deferred.out` prints exactly three
  lines. They begin
  `policy-fixture: reader-coverage-deferred · case carrier-deferred: green`,
  `policy-fixture: reader-coverage-deferred · case carrier-inprogress: red` and
  `policy-fixture: reader-coverage-deferred · case carrier-mixed: red`.
  Red when: the predicate reads `any` instead of `all` (`carrier-mixed` disposes), the token is not
  compared (`carrier-inprogress` disposes), or the branch is absent (`carrier-deferred` reds). The
  last is the state at `9dcc07a99`, which is the RED the new arm is observed in. A kit copy without
  S3's copy change also reds it, because the case then refuses or stops before its case lines.
  fixture: the case run alone, which resolves the memory-tree kit from `build_carried_repo`'s kit
  copy, as §4's "The kit copy" states.
  cost: about 4 minutes for a 10-sub-case lone run on that kit copy (PINNED, §4's measurement,
  2026-11-28). This case has three sub-cases.
- **AC4** — `for c in reader-coverage reader-coverage-declared reader-coverage-relocated reader-quoted-pattern reader-coverage-carried; do python tools/policy/check_policy.py --fixture $c > <scratch>/$c.out; echo "$c exit=$?"; done`
  runs each case once, alone, and prints five lines, each ending `exit=0`.
  `grep -c WRONG <scratch>/<case>.out` prints `0` for each of the five files.
  `grep "^policy-fixture: reader-coverage-carried · case carried-landed: red" <scratch>/reader-coverage-carried.out`
  prints one line, which keeps the no-carrier finding.
  Red when: `build_reader_coverage_repo` does not copy `design_lib.py`, so a red case refuses; the
  extraction of `read_spec_token` or `load_or_refuse` changes a verdict or a refusal text; or
  `build_carried_repo`'s copy lacks a `LEGACY_FACTORY` file or `id_grammar.py`, or skips the
  eviction, so `reader-coverage-carried` reports 9 `WRONG` or stops on `id_grammar.ConfError`, as §4
  measured.
  fixture: each case run alone. At `9dcc07a99` the four `build_reader_coverage_repo` cases already
  exit 0 alone with no `WRONG`, and `reader-coverage-carried` reports 9 `WRONG`, §4's first fault
  (PINNED, lone runs on a scratch worktree of `9dcc07a99`, 2026-11-28). So that case's exit is the
  RED this criterion observes the copy change in.
  cost: about 12 minutes in all. At the base the four `build_reader_coverage_repo` cases took
  215 s, 126 s, 64 s and 79 s (PINNED, the lone runs above, 2026-11-28), and
  `reader-coverage-carried` on §4's patched copy took 4 minutes.
- **AC5** — `grep -n "every spec carrying it is DEFERRED" help/policy.md tools/policy/README.md` prints
  at least one line in each file. In `help/policy.md` that line sits between the
  `## Every key whose build has landed has a reader` heading and `## Who may change the policy file`,
  inside a bare fence. The bullet holding it names the working tree and what brings the finding back.
  `grep -n "^| \`arm_reader_coverage\` |" tools/policy/README.md` prints two rows. The first sits under
  `## The arms`, and its line holds `every spec carrying it is DEFERRED` and `**Carries:**`. The second
  sits under `## Each arm in an adopter` and is byte-equal to the base's line,
  `tools/policy/README.md@c8887f40:964`, the README blob at `9dcc07a99`.
  Red when: the page or the README does not name the line, the page puts it in a `bash`, `sh` or
  `console` fence, which the `help page commands` leg would run, or the change lands in the adopter
  table's row instead of `## The arms`.

## 7. Gates

`policy check` · `policy fixtures` · `docs` · `help page commands` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms`

New arm: tools/policy/check_policy.py · covers AC3 · the `reader-coverage-deferred` case, run alone on S3's kit copy, first before S1's branch exists, where `carrier-deferred` reds and the run exits 1; then staged with `any` for `all` (`carrier-mixed`) and with the token comparison removed (`carrier-inprogress`) · none

## 8. Open questions

- **F1 — How do AC3 and AC4 observe cases that refuse when run alone?** RESOLVED (owner,
  2026-11-28): C, the owner's answer "C: fix the copy" in
  `2026-11-28-prompt-TOOL-aDeferredReader-1-revision-3`. The answer named two files. A lone run on a
  scratch worktree of `9dcc07a99` measured that the copy also needs `id_grammar.py`, and that each
  sub-case needs the copied modules evicted from `sys.modules` (§4, "The kit copy"). Both serve the
  answer's stated outcome, a lone case that resolves from its kit copy and is graded by its exit,
  so S3 carries both. The fork as rev-3 put it: the revision asked for the full fixture run. The
  `bar` join of `tools/check-spec-tokens.py` refuses that run as an acceptance
  command, because it is the `policy fixtures` leg's suite (ceiling 2420 s, DERIVED from `tools/gate-legs.json@260c23c1:4108`),
  and the role allows no suite as an acceptance observation.
  - A. Run each case alone with `PYTHONPATH=tools/memory-tree`, reading only the case's own lines.
    This is how rev-3 wrote AC3 and AC4. It does not fix the fault. Its cost is that each run
    exits 1 on `guard-trace`, so the observation is a grep, not an exit.
  - B. Keep the full run, and add a waiver row for the token to the `bar` join's waiver file. That
    file is outside this spec folder, and the waiver overrides a Level-5 rule.
  - C. Copy `legacy_ledger.py` and `coverage_join.py` beside the kit copy in `build_carried_repo`.
    `legacy_ledger.py` imports `backlog` and `coverage_join`, and `LEGACY_FACTORY`
    (`tools/policy/check_policy.py@8874852d:3729`) already names those three files.
    `RUN_READER_MODULES` and the production refusal stay as they are. The lone cases then resolve
    from the kit copy, and AC3 and AC4 drop `PYTHONPATH` and read the exit. The cost is that this
    reverses the revision's item 2 ("This unit does not fix it"), and that no lone run with the copy
    has been made yet. The full-run bypass of `kit-root-threaded` stays, because `sys.modules` still
    holds the real kit's `legacy_ledger` from earlier cases.
  - Recommendation: C. It is a one-tuple change to a function S3 already edits, and it gives AC3 and
    AC4 an exit that means something. If C is picked, S3 gains that bullet, §3's non-goal narrows to
    the full-run bypass, and AC3 and AC4 lose their `PYTHONPATH` prefix and their `guard-trace`
    caveat. If the revision's item 2 stands, A as written.

## 9. Revision log

- rev-1 · 2026-11-28 · initial draft.
- rev-2 · 2026-11-28 · S5 · AC5 · S5's first bullet named the `Each arm in an adopter` table and a
  reds cell, while its pin `@c8887f40:558` holds the `## The arms` row, with `Reads` and `Finds`
  cells. It now names that row and its two cells and says what each gains. It also states that the
  adopter-table row at `:964` does not change, and why. AC5 observes both rows. Raised by the builder
  in `2026-11-28-prompt-TOOL-aDeferredReader-1-revision`.
- rev-3 · 2026-11-28 · §3 · §5 · §7 · §8 · AC3 · AC4 · AC3 and AC4 ran their fixture cases alone,
  and run alone a case built on `build_carried_repo`'s kit copy refuses at
  `No module named 'legacy_ledger'`, a fault already at `9dcc07a99`. The revision asked that both
  read their cases from the full fixture run. That run is the `policy fixtures` leg's suite, which
  the spec-token checker's `bar` join refuses as an acceptance command. So both now run their cases
  alone with `PYTHONPATH=tools/memory-tree`, the import path the full run gives them, and read only
  the case's lines. The §7 arm line reads its RED the same way. §3 now records the fault and the
  `kit-root-threaded` bypass it causes as out of scope, with a hands-off edge to a follow-up unit.
  §8 gains F1 on the observation route. Raised by the builder in
  `2026-11-28-prompt-TOOL-aDeferredReader-1-revision-2`.
- rev-4 · 2026-11-28 · S3 · §3 · §4 · §5 · §7 · §8 · §10 · AC3 · AC4 · The owner resolved F1 as C in
  `2026-11-28-prompt-TOOL-aDeferredReader-1-revision-3`, so the header gains its `ratified` pointer.
  S3 gains the kit-copy bullet. Lone runs on a scratch worktree of `9dcc07a99` showed that the two
  files the answer named are not enough: the copy also needs `id_grammar.py`, and each sub-case needs
  the copied modules evicted from `sys.modules`. §4 gains "The kit copy" with those measurements. AC3
  and AC4 drop the `PYTHONPATH` prefix and the `guard-trace` caveat, and grade each lone run by its
  exit, its `WRONG` count and its case lines. The §7 arm line and §5's testing line follow. §3's
  non-goal and its edge keep only observing `kit-root-threaded` in the full run, as a follow-up.
  §10 names `LEGACY_FACTORY` as a reused seam.
- rev-5 · 2026-11-28 · §4 · §7 · Files touched gains `memory/map/generated/symbols.json`, and Rollout
  names its regeneration by `python tools/codebase-map/gen_map.py --write`. §7 gains `recall floor`
  and `recall floor arms`, the legs whose guard that path trips. The pre-commit hook's
  `test_generated_artifacts_are_fresh` refused the commit because the new functions are missing from
  that file. Raised by the builder in `2026-11-28-prompt-TOOL-aDeferredReader-1-revision-4`.
- rev-6 · 2026-11-28 · §5 · §8 · §9 · AC4 · The bar's `writing practice (records and units)` leg
  redded seven unpinned figures. The two leg ceilings are now DERIVED from their
  `tools/gate-legs.json` lines, and AC4's four lone-run timings are PINNED to those runs. The
  `3 records` hit was rev-3's line reading `§3 records`, a section number and not a count, so it
  now reads `§3 now records`. No other text changes. Raised in
  `2026-11-28-prompt-TOOL-aDeferredReader-1-11-spec-writer`.

## 10. Reuse audit

`python tools/codebase-map/reuse_lookup.py "read the status token and the node carries binding lines of a build's spec files in the working tree"`
named `unfenced_lines`, `read_blobs_at` and `read_bindings` of `tools/memory-tree/tree_lib.py` and
`read_design_conf` of `tools/memory-tree/design_lib.py`. `read_bindings` reads a record's
`**Serves:**` kind line, not a `**Carries:**` binding, so it does not fit. The seams extended are
`tools/memory-tree/design_lib.py#parse_binding_lines` with its `CARRY` grammar, reached through
`tools/policy/policy.py#load_design_lib`; `tools/memory-tree/design_lib.py#build_spec_file_re`; and
`tree_lib.HDR_RE` through the `read_spec_token` extracted from
`tools/policy/check_policy.py#derive_landed_builds`. The other seams are `read_memory_root`,
`read_git_or_refuse`, the `disposed` list of `check_reader_coverage`, and `build_carried_repo` and
`print_checks` for the fixture. The kit copy reuses `LEGACY_FACTORY`
(`tools/policy/check_policy.py@8874852d:3729`), the legacy-homes fixture's names for
`legacy_ledger.py` and its two imports, instead of retyping them. `tools/check-spec-tokens.py` builds a node-carrier map with
`parse_binding_lines` at `tools/check-spec-tokens.py@cfcce684:1455`. That file is a repo-root tool, not a kit
module the policy kit can reach, so it is a second caller of the parser, not a seam to share. Recall
returned TOOL-dGroundRules-8, TOOL-dLandedOwners-3, TOOL-dTrackedAtlas-5 and TOOL-dIndexedDesign-16.
None of them argues against a status-gated disposition.

Recall terms used: `--terms "reader coverage arm_reader_coverage unscanned-readers disposition carries node policy-key DEFERRED landed owner"`
