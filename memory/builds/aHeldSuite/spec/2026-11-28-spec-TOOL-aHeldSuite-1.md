# TOOL-aHeldSuite-1 — the codebase-map and drift-audit held self-tests green again, each red fixed at its cause

**Status:** CLOSED · rev-5 · 2026-11-28 · node a · Tier-1 · base 9dcc07a9 · streams tooling · order 1 · ratified 2026-11-28

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-28-build-TOOL-aHeldSuite-1-1-acceptance-ledger.md](../build/2026-11-28-build-TOOL-aHeldSuite-1-1-acceptance-ledger.md) | journal | — |
| [2026-11-28-build-TOOL-aHeldSuite-1-red-fix-1.md](../build/2026-11-28-build-TOOL-aHeldSuite-1-red-fix-1.md) | red-fix | — |
| [2026-11-30-build-TOOL-aHeldSuite-1-override-1.md](../build/2026-11-30-build-TOOL-aHeldSuite-1-override-1.md) | override | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-1-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-1-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-2-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-2-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-3-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-3-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-4-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-4-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-brief.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-brief.md) | research | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-divergence.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-divergence.md) | research | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-fix.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-fix.md) | research | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-pins.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-pins.md) | research | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-revision.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-revision.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`tools/codebase-map/selftest.py` and `tools/drift-audit/selftest.py` both exit 0 run directly. Each
of their reds is fixed where it was caused, and each fix is recorded under the unit whose commit
caused it. The reds are the four at `origin/main` 9dcc07a99 and the three the close's direct runs at
743f3709c found once items 2 and 4 let both suites run further. The fixes are two kit lines and five
fixture repairs.

## 2. Scope (IN)

- **S1** — Item 1, caused by 3b9d71f75 (`TOOL-dTotalRecall-13`'s red fix): `_KIT_DIR` in
  `tools/codebase-map/map_lib.py` takes its directory through `os.path.abspath`, never `resolve()`,
  so the arm "kit commits to abspath, never resolve() (review B2)" passes. Observed by AC1 and AC5.
- **S2** — Item 2, caused by 9cb93347d (`PLAY-dOrderedCharter-19`, which made the map require
  memory-tree's `coverage_join`): in `tools/codebase-map/selftest.py`, the e2e fixture of
  `test_remedy_paths_are_real` copies the memory-tree kit beside the map kit, and each stub kit of
  `test_gate_template_finds_the_kit` carries a `coverage_join.py` stub. Observed by AC2 and AC5.
- **S3** — Item 3, caused by 3a7a51471 (`TOOL-dWitnessedBar-16`): the baseline arm of
  `test_baseline_additions_from_git` asserts the note `derive_baseline_additions` gives,
  `compared at upstream/main tip`, never the base sha the note does not carry. Observed by AC3
  and AC5.
- **S4** — Item 4, caused by 3a7a51471: in `tools/drift-audit/selftest.py`, both trace-waiver
  fixture rows are written in the ledger's five-field grammar, disposition `seeded`, through one
  function, `render_waiver_row`, and the asksignals arm makes its stub generator directory `exist_ok`. Observed
  by AC4 and AC5.
- **S5** — Each of the seven fix commits carries one `Red-fix: <leg>` trailer and owes one red-fix
  record, written by `build_records.py new red-fix` under the causing unit's build as the commit
  directly after its fix. Observed by AC6.
- **S6** — Item 5, caused by 3a7a51471: the e2e fixture of `test_remedy_paths_are_real` is a real
  git repository holding one commit before `--scaffold` runs, so `--seed-baseline` finds a HEAD sha.
  Observed by AC7, AC10 and AC11.
- **S7** — Item 6, caused by 3a7a51471: the arm "citations: the report returns in a tree with
  drift-audit and no id grammar kit" of `test_source_cited_ids` asks whether the fixture holds the
  grammar kit's `id_grammar.py`, never whether the directory exists. Observed by AC8, AC10 and AC11.
- **S8** — Item 7, caused by 202a354a4 (`TOOL-dTotalRecall-5`): the `--gate-health --fixture` mode
  of `tools/drift-audit/drift_report.py` copies `backlog.py` and `id_grammar.py` into its scratch
  repository's memory-tree kit beside the three files it copies today. Observed by AC9, AC10 and
  AC11.

## 3. Non-goals (OUT)

- No change to `tools/memory-tree/coverage_join.py`, `tools/memory-tree/legacy_ledger.py` or
  `tools/lib/compare_base.py`. The kit code is right and the fixtures are stale, except item 1, where
  the kit line breaks the kit's own lint, and item 7, where the kit's own fixture mode is stale.
- In `tools/drift-audit/drift_report.py`, nothing but item 7's memory-tree file tuple in the
  `--gate-health --fixture` mode, which the owner allowed at §7 F2.
- Nothing under `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` or `tools/policy/`.
- No other held suite, no `GATE_SELFTESTS=1` bar, and no landing without the owner's explicit ask.
- No arm is added and none is loosened. S3's equality is stricter than the containment it stands
  for. S7's predicate is the one the drift kit resolves the grammar kit by, so it is no looser than
  the arm's name. Every arm keeps its label, so neither suite's executed count drops.
- A red past items 5 to 7 is held to §7 F1's rule. Items 6 and 7 are F1's drift-audit reds. Item 5
  is the codebase-map arm item 2 unmasked, a stale fixture inside the lane, which the brief carries
  under the goal that both suites exit 0.
- No shared git helper extracted from the in-file `run_git` closures of
  `tools/codebase-map/selftest.py`. That refactor touches arms that pass and is a unit of its own.
- The specs of the four causing units, which stay as they are; only their builds gain a record.
  The exception is each spec's generated `gen:spec-records` block, which a record commit's
  pre-commit render regenerates to list the new record, and which is never hand-edited.

## 4. Design

Items 1 to 4 were read at the base 9dcc07a99, where the three files are blobs
`tools/codebase-map/map_lib.py@50f0bb5207fc8fc7accb31b7b58013e289218d75`,
`tools/codebase-map/selftest.py@6bfe7f23976c11c281569a0876afcf81dc650133` and
`tools/drift-audit/selftest.py@360d1f5f40bbae546328b008f026dd26c0b08a45`. Items 5 to 7 were read
at 743f3709c, where the files are the blobs the item sections cite. Each cause was attributed with
`git log -S` on the failing line: AC5 observes items 1 to 4 and AC11 observes items 5 to 7.

### Item 1 — the kit dir

`tools/codebase-map/map_lib.py@50f0bb5207fc8fc7accb31b7b58013e289218d75:53` reads
`_KIT_DIR = str(Path(__file__).resolve().parent)`. The line becomes
`_KIT_DIR = str(Path(os.path.abspath(__file__)).parent)`, the form `map_lib.py#kit_dir` already
uses, and `os` is imported at `tools/codebase-map/map_lib.py@50f0bb5207fc8fc7accb31b7b58013e289218d75:39`.
The arm `tools/codebase-map/selftest.py#test_kit_commits_to_abspath` flags any kit line that is not
a comment and carries both `__file__` and `.resolve()`.

### Item 2 — the two fixtures that lack memory-tree

`tools/codebase-map/map_lib.py@50f0bb5207fc8fc7accb31b7b58013e289218d75:1287` raises `MapError`
when `resolve_kit_dir` finds no memory-tree kit holding `coverage_join.py`. The e2e fixture of
`tools/codebase-map/selftest.py#test_remedy_paths_are_real` copies only the map kit
(`tools/codebase-map/selftest.py@6bfe7f23976c11c281569a0876afcf81dc650133:447`). The fix adds the
line `tools/codebase-map/selftest.py#test_shell_layer_needs_no_lexicon_kit` already carries
(`tools/codebase-map/selftest.py@6bfe7f23976c11c281569a0876afcf81dc650133:2636`) directly after it:

```python
shutil.copytree(m.MEMORY_TREE_DIR, kit.parent / Path(m.MEMORY_TREE_DIR).name,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
```

`tools/codebase-map/test_codebase_map.template.py` puts the kit dir first on `sys.path` and then
imports `coverage_join as cj` at module level, which 9cb93347d added. The `probe` helper of
`tools/codebase-map/selftest.py#test_gate_template_finds_the_kit` writes stub `map_lib.py` and
`map_extractors.py` files only (`tools/codebase-map/selftest.py@6bfe7f23976c11c281569a0876afcf81dc650133:296`).
The fix writes a third stub, an empty `coverage_join.py`, beside them, and the stub comment above
them names all three. The template reads `cj` only inside its test functions, so an empty module
satisfies the import.

### Item 3 — the baseline note

`tools/codebase-map/selftest.py@6bfe7f23976c11c281569a0876afcf81dc650133:1801` asserts
`seeded[:12] in note`. The note is `f"compared at {why}"`
(`tools/memory-tree/coverage_join.py@9d22d58aab24b68cb2a2857a1e843f4b3a18781a:209`), and at that
point of the fixture it reads `compared at upstream/main tip`, as the red shows. The line becomes
`assert same == {} and note == "compared at upstream/main tip", (same, note)`.

### Item 4 — the waiver rows and the asksignals directory

The drift kit reads `memory/project/trace-waiver.txt` through `ctx.ledger.read_rows(wpath, 2)`
(`tools/drift-audit/drift_report.py@1c634d860feb96e01e6c15de71bdebeae83f6433:1295`), and a refused
row becomes a finding reading `not a ledger row, so it waives nothing`. The ledger's row is
`<spec path>\t<unit>\t<count>\t<sha>\t<disposition>`. `legacy_ledger.py#_parse_rows` refuses a
count below 1 or not a digit, a sha outside `[0-9a-f]{8,40}`
(`tools/memory-tree/legacy_ledger.py@af0f487303f5cdf49ef1941b03659571566adfb8:139`), and a
disposition that is not `seeded` or one of `carried:`, `deferred:`, `keep:` and `widened:` followed by
a token, the `DISPOSITION_RE` check
(`tools/memory-tree/legacy_ledger.py@af0f487303f5cdf49ef1941b03659571566adfb8:140`), applied at
`tools/memory-tree/legacy_ledger.py@af0f487303f5cdf49ef1941b03659571566adfb8:329`.
`memory/project/trace-waiver.txt` writes its nine rows that way, each disposition `seeded`, counted
with `cut -f5` on 2026-11-28. The fixture writes two three-field rows:

| Site | Row today | Arms it reds |
|---|---|---|
| `tools/drift-audit/selftest.py@360d1f5f40bbae546328b008f026dd26c0b08a45:879` | the `TOOL-aWaived-1` row, `no subject can name it` | "a waived spec is silent", "TRACE_WAIVER reads the registry where it is declared", "a waiver row whose spec is gone becomes a finding of its own" |
| `tools/drift-audit/selftest.py@360d1f5f40bbae546328b008f026dd26c0b08a45:941` | the `TOOL-aRecords-1` row, `declared twice` | "the verb beside a waiver row reports the row stale, naming the declaration" |

Both sites call one new module-level function:

```python
def render_waiver_row(spec_rel: str, unit: str) -> str:
    """One trace-waiver row in the ledger's five-field grammar: count 1, a 40-hex sha, `seeded`."""
    return f"{spec_rel}\t{unit}\t1\t{'0' * 40}\tseeded\n"
```

The sha is a fixed 40-hex string because the reader grades its shape only. The disposition is
`seeded`, the form every row of `memory/project/trace-waiver.txt` writes. The rows' old prose notes
are dropped: no arm reads them, and the reader refuses them as kind `disposition`.

`tools/drift-audit/selftest.py@360d1f5f40bbae546328b008f026dd26c0b08a45:405` has `make_repo` create
`<repo>/memory-tree` since 3a7a51471, so `(r / _mt).mkdir()` at
`tools/drift-audit/selftest.py@360d1f5f40bbae546328b008f026dd26c0b08a45:1589` raises
`FileExistsError` and ends the suite. It becomes `(r / _mt).mkdir(exist_ok=True)`. The stub
`gen_build_index.py` written next lands beside `make_repo`'s three copied files and overwrites none.

### Item 5 — the e2e fixture has no HEAD

`--scaffold` calls `_seed_baseline`
(`tools/codebase-map/gen_map.py@4f3a12aa18beb196083a705337714e4d28c54e30:265`), which reads HEAD
through `m.LL.read_head_sha` and raises `MapError` reading `--seed-baseline: <why>, so the seeded
rows have no sha to carry` where it gets none
(`tools/codebase-map/gen_map.py@4f3a12aa18beb196083a705337714e4d28c54e30:168`). 3a7a51471 added
that read. The e2e fixture of `test_remedy_paths_are_real` stands in for a repository with
`(repo / ".git").mkdir()`
(`tools/codebase-map/selftest.py@9108d7c5f413bb773abafa2aba03b6c9f94beb61:452`). An empty `.git`
directory is no repository, so git reads upward, finds none, and the reason is `no HEAD: fatal: not
a git repository`. Item 2's `coverage_join` red sat earlier in the same arm and masked it.

The fix deletes that line. After the last fixture file is written, the `map_extractors.py` stub
(`tools/codebase-map/selftest.py@9108d7c5f413bb773abafa2aba03b6c9f94beb61:463`), and before
`run(..., "--scaffold")`, the fixture runs three git calls in `repo`, each asserted to exit 0:

```python
genv = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull,
            GIT_CONFIG_NOSYSTEM="1", GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t",
            GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
for a in (("init", "-q"), ("add", "-A"), ("commit", "-qm", "e2e fixture", "--no-verify")):
    g = subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, env=genv)
    assert g.returncode == 0, f"git {' '.join(a)}: {g.stderr.strip()[:200]}"
```

The environment is the one the file's git arms build
(`tools/codebase-map/selftest.py@9108d7c5f413bb773abafa2aba03b6c9f94beb61:1743`), plus the author
and committer names those arms set with `git config` instead. The `run` helper keeps its own
environment, so the scaffold runs with the caller's git config as it does today.

### Item 6 — the grammar kit asked by its file

The arm's predicate is `not (resolve_grammar_name() and (r / resolve_grammar_name()).exists())`
(`tools/drift-audit/selftest.py@24ef7f7414f47a4eaca98f170fd7c545353e2d2e:2958`).
`resolve_grammar_name` answers `memory-tree` in this install since 2d03321ab
(`tools/drift-audit/selftest.py@24ef7f7414f47a4eaca98f170fd7c545353e2d2e:84`). Since 3a7a51471,
`make_repo` makes that directory for the ledger factory and copies `legacy_ledger.py`, `backlog.py`
and `coverage_join.py` into it, never `id_grammar.py`
(`tools/drift-audit/selftest.py@24ef7f7414f47a4eaca98f170fd7c545353e2d2e:405`). The drift kit
resolves the grammar kit by that file
(`tools/drift-audit/drift_report.py@1c634d860feb96e01e6c15de71bdebeae83f6433:746`), so the fixture
holds no grammar kit and the arm reds on the directory alone. The predicate becomes:

```python
not (resolve_grammar_name() and (r / resolve_grammar_name() / "id_grammar.py").exists())
```

The `and read_signal()["signal"]` half and the label stay as they are.

### Item 7 — the gate-health fixture's memory-tree files

The `--gate-health --fixture` mode lays out a scratch repository holding `drift_report.py` and a
memory-tree kit of `("build_records.py", "design_lib.py", "tree_lib.py")`
(`tools/drift-audit/drift_report.py@1c634d860feb96e01e6c15de71bdebeae83f6433:3834`).
202a354a4 made `build_records.py` import `id_grammar` at load
(`tools/memory-tree/build_records.py@588abac68a357cc6048335459b90c7c3504d9218:187`).
`id_grammar.read_slug_policy` calls `tree_lib.read_policy_value`
(`tools/memory-tree/id_grammar.py@d5560e1d4a30bb26a8dff832928b7a711a426e93:350`), which imports
`backlog` inside the function
(`tools/memory-tree/tree_lib.py@91a78b6a4c8cf17de5bc6175b3ddec10db08ff46:234`). The tuple becomes,
sorted:

```python
("backlog.py", "build_records.py", "design_lib.py", "id_grammar.py", "tree_lib.py")
```

The tuple may wrap inside its parentheses. No other byte of `drift_report.py` changes.

### The commits and their records

| Commit | Item | Paths | `Red-fix:` leg | Record under |
|---|---|---|---|---|
| 1 | 1 | `tools/codebase-map/map_lib.py` | `codebase-map kit selftest` | `memory/builds/dTotalRecall/build/`, unit `TOOL-dTotalRecall-13` |
| 2 | 2 | `tools/codebase-map/selftest.py` | `codebase-map kit selftest` | `memory/builds/dOrderedCharter/build/`, unit `PLAY-dOrderedCharter-19` |
| 3 | 3 | `tools/codebase-map/selftest.py` | `codebase-map kit selftest` | `memory/builds/dWitnessedBar/build/`, unit `TOOL-dWitnessedBar-16` |
| 4 | 4 | `tools/drift-audit/selftest.py` | `drift-audit selftest` | `memory/builds/dWitnessedBar/build/`, unit `TOOL-dWitnessedBar-16` |
| 5 | 5 | `tools/codebase-map/selftest.py` | `codebase-map kit selftest` | `memory/builds/dWitnessedBar/build/`, unit `TOOL-dWitnessedBar-16` |
| 6 | 6 | `tools/drift-audit/selftest.py` | `drift-audit selftest` | `memory/builds/dWitnessedBar/build/`, unit `TOOL-dWitnessedBar-16` |
| 7 | 7 | `tools/drift-audit/drift_report.py` | `drift-audit selftest` | `memory/builds/dTotalRecall/build/`, unit `TOOL-dTotalRecall-5` |

Commits 1 to 4 landed before rev-4. Commits 5 to 7 are built on the branch head in that order.

Each fix commit names `TOOL-aHeldSuite-1` in its subject and carries its `Red-fix:` trailer beside
`Pass: none`, the inline lane's form (`memory/guides/UNATTENDED-PROTOCOL.md@d57347d0ffc2de016652d1006036bf822989b135:727`).
It fits the lane's limits the brief states: one path, no added path and no spec path. Its record is the next commit, written by
`python tools/memory-tree/build_records.py new red-fix --build <slug> --unit <id> --leg <leg>
--red-line <the FAIL line> --commit <fix sha> --rerun <probe command · result>`.

The record cannot wait for the close. Under `--staged`, check 31 grades HEAD alone and refuses a
commit on top of a `Red-fix:` HEAD whose record is not in the index (`memory/HYGIENE.md`, check 31).
So each `--rerun` is the builder's own probe of the fixed code for that item and its result, never a
suite arm called by name. Item 4's, for example, is `legacy_ledger.read_rows` over a file holding the
row `render_waiver_row` returns, reading 1 keyed and 0 refused. Item 5's is `read_head_sha` over a
repository made by the three git calls, reading a 40-hex sha. Item 6's is the new predicate over a
`make_repo` tree, reading true. Item 7's is AC9's five `--fixture` runs, each reading its `ok` line.
The AC1 to AC4 and AC7 and AC8 arm probes stay the close's.

A record commit stages a memory path, so its pre-commit hook runs the hygiene leg's staged form,
renders the moved index on a check 9 refusal, and grades again (`.githooks/pre-commit`, the
memory-tree hygiene block). The main loop observed that hook run past 120 s (PINNED, 2026-11-28), so a record commit is
run with a 600 s bound (PINNED, 2026-11-28) rather than killed at the default.

### Inventory

| Name | Kind | Where |
|---|---|---|
| `render_waiver_row(spec_rel, unit)` | function, new | `tools/drift-audit/selftest.py`, module level |

The name leads with `render`, which `.lexicon.conf` declares, checked with
`python tools/lexicon/lexicon.py --suggest render_waiver_row --as py.function` on 2026-11-28.
Item 5's `genv` is a local of one arm, the way the file's git arms name their `env`, and mints no
module name.

### What it does not check

- That a fixture sha names a commit: the reader grades the sha's shape only, so neither does S4.
- That the gate-health fixture's copy list follows `build_records.py`'s imports. The list is named,
  not derived, so the next sibling `build_records.py` imports at load reds the same ten arms.
- Whether any arm past items 5 to 7 is red; that is F1, and the close's direct run is what shows it.

### Files touched (estimate)

`tools/codebase-map/map_lib.py`
`tools/codebase-map/selftest.py`
`tools/drift-audit/selftest.py`
`tools/drift-audit/drift_report.py`
`memory/builds/dTotalRecall/build/`
`memory/builds/dOrderedCharter/build/`
`memory/builds/dWitnessedBar/build/`
`memory/LIVE.md`
`memory/builds/dTotalRecall/README.md`
`memory/builds/dOrderedCharter/README.md`
`memory/builds/dWitnessedBar/README.md`
`memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-13.md`
`memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-5.md`
`memory/builds/dOrderedCharter/spec/2026-10-23-spec-PLAY-dOrderedCharter-19.md`
`memory/builds/dWitnessedBar/spec/2026-10-25-spec-TOOL-dWitnessedBar-16.md`

The record commits' pre-commit render regenerates the last eight, and none is hand-edited. Each of
the four specs changes in its `gen:spec-records` block only.

### Alternatives rejected

- Loosening `test_kit_commits_to_abspath` to admit `map_lib.py`'s line: the arm's reason, a
  junctioned kit dir anchoring to the link target, holds for `_KIT_DIR` as for every other line.
- An optional `coverage_join` import in `map_lib.py`: `PLAY-dOrderedCharter-19` made the
  requirement deliberate, so the fixtures follow the kit.
- One fix commit per causing commit, items 3 and 4 together: the two fix different suites, so the
  commit would carry two `Red-fix:` legs and could not name one red line. Items 5 and 6 stay apart
  for the same reason.
- Item 5 by `git init` alone: `legacy_ledger.py#read_head_sha` answers `NULL_SHA` for an unborn
  HEAD, so the seeded rows would carry a sha naming no commit, where an adopting repository has one.
- Item 6 by keeping `memory-tree/` out of the citations fixture: `make_repo` lays it out for the
  ledger factory every signal reads, and the arm asks about the grammar kit, not the directory.
- Item 7 by copying the whole memory-tree kit, as item 2's fixture does: it ends the named-list gap
  of "What it does not check", but it is more than the one tuple §7 F2 allowed.

## 5. Acceptance criteria

Every command runs from the root of the tree it names, with these names set. Fixture directories go
under `$TEMP/hsf` and are fresh per run; probe output goes to the run's scratch directory `$S`.

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
S=<the run's scratch directory>
export PYTHONDONTWRITEBYTECODE=1
rm -rf "$TEMP/hsf"
: > "$S/sel"    # the empty selection record AC9's runs pass
```

```python
# cm_arm.py <fixture dir> <arm>...    run from the root of the tree under test
import pathlib, sys
sys.path.insert(0, "tools/codebase-map")
import selftest as s
for i, arm in enumerate(sys.argv[2:]):
    fn = getattr(s, arm)
    d = pathlib.Path(sys.argv[1], str(i))
    d.mkdir(parents=True)
    try:
        fn(d) if fn.__code__.co_argcount else fn()
        print(arm, "ok")
    except Exception as e:
        print(arm, "FAIL", type(e).__name__, (str(e).strip().splitlines() or [""])[-1][:160])
```

```python
# da_arms.py <fixture dir> <arm>...    run from the root of the tree under test
import os, pathlib, sys
sys.path.insert(0, "tools/drift-audit")
import selftest as s
os.environ.update(GIT_AUTHOR_NAME="selftest", GIT_AUTHOR_EMAIL="selftest@example.com",
                  GIT_COMMITTER_NAME="selftest", GIT_COMMITTER_EMAIL="selftest@example.com",
                  GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")
d = pathlib.Path(sys.argv[1])
d.mkdir(parents=True)
for arm in sys.argv[2:]:
    getattr(s, arm)(d)
print("FAILS", len(s.FAILS), *s.FAILS, sep="\n")
```

`da_arms.py` calls the arms it is named in the order given, which is `main`'s order, and sets the
environment `main` sets. Its first arm is always `test_one_signal_matches_report`, which derives
the signal map `read_one_signal` reads. A raised exception ends it with a traceback.

- **AC1** — When `"$PY" "$S/cm_arm.py" "$TEMP/hsf/a1" test_kit_commits_to_abspath` runs at the
  branch head, it prints `test_kit_commits_to_abspath ok`.
  Red when: `_KIT_DIR` is spelled with `.resolve()` again, where it prints
  `test_kit_commits_to_abspath FAIL AssertionError` naming `tools/codebase-map/map_lib.py@50f0bb52:53`.
- **AC2** — When `"$PY" "$S/cm_arm.py" "$TEMP/hsf/a2" test_gate_template_finds_the_kit
  test_remedy_paths_are_real` runs at the branch head, it prints
  `test_gate_template_finds_the_kit ok` and `test_remedy_paths_are_real ok`.
  Red when: the `coverage_join.py` stub is not written, where the first prints `FAIL` with
  `No module named 'coverage_join'`; and the memory-tree copy is not made, where the second prints
  `FAIL` with `codebase-map requires the memory-tree kit's coverage_join.py`.
- **AC3** — When `"$PY" "$S/cm_arm.py" "$TEMP/hsf/a3" test_baseline_additions_from_git` runs at the
  branch head, it prints `test_baseline_additions_from_git ok`.
  Red when: the assertion wants `seeded[:12] in note` again, where it prints `FAIL AssertionError`
  with `({}, 'compared at upstream/main tip')`; and a note naming another tip fails the new equality.
- **AC4** — When `"$PY" "$S/da_arms.py" "$TEMP/hsf/a4" test_one_signal_matches_report
  test_signals_can_move test_backlog_ask_signals` runs at the branch head, it exits 0 and its
  last output line is `FAILS` followed by `0`, with no traceback.
  Red when: either waiver row is written in three fields, or with a disposition other than
  `seeded`, where the `FAILS` count is non-zero and names that row's arms; and the directory is made without `exist_ok`, where it ends in
  `FileExistsError` naming `asksignals\memory-tree` before printing `FAILS`.
  cost: three fixture arms, minutes.
- **AC5** — When each probe of AC1 to AC4 runs in a clone at `$TEMP/hsc`, checked out detached at
  the commit the table names and then at that commit's parent, the item's arm FAILs at the commit and
  passes at the parent. For AC4 the parent's `FAILS` count is `0` with no traceback, and the
  commit's output carries a `FAIL` line for each of the four waiver arms of §4 "Item 4" and ends in
  `FileExistsError`.

  | Probe | Commit |
  |---|---|
  | AC1's | `3b9d71f75` |
  | AC2's | `9cb93347d` |
  | AC3's | `3a7a51471` |
  | AC4's | `3a7a51471` |

  Red when: an item is attributed to a commit that did not cause it, where its arm reads the same at
  the commit and at its parent.
  cost: eight probe runs over four clone checkouts, tens of minutes.
  fixture: the clone is made with `git clone -q --shared` from the worktree and deleted after.
- **AC6** — When `"$PY" tools/memory-tree/build_records.py join red-fix` runs at the branch head
  after the last record commit, it exits 0 and its summary line reads `0 owed`, and
  `git log --format=%s -7 --grep "^Red-fix:"` lists the seven fix commits of §4 "The commits and
  their records".
  Red when: a fix commit has no record, where the join prints a `J1` line naming its sha and exits 1.
- **AC7** — When `"$PY" "$S/cm_arm.py" "$TEMP/hsf/a7" test_remedy_paths_are_real` runs at the branch
  head, it prints `test_remedy_paths_are_real ok`.
  Red when: the fixture's `.git` is a bare `mkdir` again, or the commit is made after `--scaffold`,
  where it prints `test_remedy_paths_are_real FAIL AssertionError` naming
  `--seed-baseline: no HEAD`.
- **AC8** — When `"$PY" "$S/da_arms.py" "$TEMP/hsf/a8" test_one_signal_matches_report
  test_source_cited_ids` runs at the branch head, it exits 0 and its last output line is `FAILS`
  followed by `0`, with no traceback.
  Red when: the predicate asks whether the `memory-tree` directory exists again, where `FAILS` is
  `1` and names `citations: the report returns in a tree with drift-audit and no id grammar kit`.
  cost: two fixture arms, minutes.
- **AC9** — When `(cd tools/drift-audit && "$PY" drift_report.py --gate-health --fixture "$c"
  --selection "$S/sel")` runs at the branch head for each `$c` of `differs`, `lower`, `short`,
  `write` and `held`, each run exits 0 and prints `gate-health fixture <case> ok`.
  Red when: the tuple lacks `id_grammar.py`, where no run prints its `ok` line and the output names
  `No module named 'id_grammar'`; and it lacks `backlog.py`, where the output names
  `No module named 'backlog'`.
- **AC10** — When AC7's, AC8's and AC9's probes run in a clone at `$TEMP/hsc` checked out detached
  at `743f3709c`, each reads as its `Red when:` names: AC7's prints `FAIL` naming
  `--seed-baseline: no HEAD`, AC8's `FAILS` count is `1` naming the citations arm, and none of AC9's
  five runs prints its `ok` line, each naming `No module named 'id_grammar'`.
  Red when: an item's arm passes at `743f3709c`, where the item fixed a red that was not there.
  cost: seven probe runs over one clone checkout, minutes.
  fixture: the clone is made with `git clone -q --shared` from the worktree and deleted after.
- **AC11** — When `git log --format=%h -S'read_head_sha(m.repo_root())' 743f3709c --
  tools/codebase-map/gen_map.py`, `git log --format=%h -S'mt.mkdir()' 743f3709c --
  tools/drift-audit/selftest.py` and `git log --format=%h -S'from id_grammar import SlugPattern'
  743f3709c -- tools/memory-tree/build_records.py` run, they print `3a7a51471`, `3a7a51471` and
  `202a354a4` alone, the causes §4 and the records table name.
  Red when: an item's record names a unit whose commit did not add the line the red stands on, where
  that command prints another sha.

## 6. Gates

The close runs both suites directly and then the plain bar once. The legs below are those the files
touched keep green.

`codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `drift-audit selftest` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/codebase-map/selftest.py · covers AC1 AC2 AC3 AC7 · each item's break of AC1 to AC3 and AC7 staged · none
New arm: tools/drift-audit/selftest.py · covers AC4 AC8 AC9 · a three-field waiver row, a bare mkdir, the directory predicate and the three-file tuple, staged · none

## 7. Open questions

- **F1 — A drift-audit arm after `test_backlog_ask_signals`, first run once S4 lands, is red: is it
  fixed in this unit or filed?**
  No run at this spec's writing reached those arms: the suite's direct run at the base ended at
  `test_backlog_ask_signals`, so whether any is red is unknown.
  (a) Fixed in this unit as a further inline red-fix commit inside the lane's limits, attributed to
  its cause the way §4 attributes the four, and added to §2 by a rev bump. It meets the goal that
  the suite exits 0, but widens the unit past the brief's four items.
  (b) Filed as a new unit of this build, the close recording that the drift suite is still red.
  It keeps the brief's scope but leaves the goal unmet.
  Recommendation: (a) when the red is a stale fixture the way items 2 to 4 are and fits the lane,
  since the brief's goal is both suites at exit 0; (b) when the fix needs a file a Non-goal names.
  RESOLVED (owner, 2026-11-28): (a), "Fix it here (Recommended)": such a red is fixed in this unit
  as one more inline red-fix commit inside the lane's limits, attributed to its cause as §4
  attributes the four; (b), filing it as a new unit, for a fix that needs a file a Non-goal names.
- **F2 — Item 7's fix is one tuple in `tools/drift-audit/drift_report.py`, a file §3 named a
  Non-goal, so F1's rule files it: is the one line allowed here instead?**
  (a) Allow the one tuple, §3's Non-goal narrowed to admit it and nothing else in the file. The ten
  gate-health arms go green in this unit and the drift suite can exit 0.
  (b) File it as a new unit, the close recording ten gate-health arms red.
  Recommendation: (a), since the main loop prototyped the tuple and all five fixture cases pass.
  RESOLVED (owner, 2026-11-28): (a), "Allow the one line (Recommended)": the tuple gains
  `backlog.py` and `id_grammar.py`, and nothing else in `drift_report.py` changes.

## 8. Revision log

- rev-1 · 2026-11-28 · initial draft, from the brief 2026-11-28-prompt-TOOL-aHeldSuite-1-brief.
- rev-2 · 2026-11-28 · §7 F1 RESOLVED by the owner, option (a) with (b) for a Non-goal file, from
  2026-11-28-prompt-TOOL-aHeldSuite-1-revision; nothing else changed.
- rev-3 · 2026-11-28 · S4 · S5 · §3 · §4 · AC4 · on the builder's divergence
  2026-11-28-prompt-TOOL-aHeldSuite-1-divergence: the waiver row's fifth field is `seeded` and
  `render_waiver_row` drops `note`, §4 names the `DISPOSITION_RE` check; Files touched lists the
  record commits' rendered paths and §3 exempts the causing specs' `gen:spec-records` block; each
  `--rerun` is the builder's own code probe, a record commit run with a 600 s bound (PINNED, 2026-11-28).
- rev-4 · 2026-11-28 · §1 · S5 · S6 · S7 · S8 · §3 · §4 · AC4 · AC6 · AC7 · AC8 · AC9 · AC10 · AC11
  · §6 · §7 · from 2026-11-28-prompt-TOOL-aHeldSuite-1-fix: items 5 to 7, the three reds the close's
  direct runs at 743f3709c found, added as fix commits 5 to 7 with their records; §7 F2 records the
  owner's allowance of item 7's tuple and §3 narrows the `drift_report.py` Non-goal to it;
  `da_arms.py` takes its arms as arguments, so AC4 names its three; AC6 counts seven fix commits
  and reads `0 owed`.
- rev-5 · 2026-11-28 · §4 · AC1 · from 2026-11-28-prompt-TOOL-aHeldSuite-1-4-spec-writer: the pass legs' four
  findings pinned: AC1's red-when citation written blob-pinned at base 9dcc07a99, and §4's two
  hook-run figures and rev-3's bound marked PINNED; no design, scope or acceptance change.

## 9. Reuse audit

The seam for S2's e2e fixture is the memory-tree copy
`tools/codebase-map/selftest.py#test_shell_layer_needs_no_lexicon_kit` already makes, reused line
for line; S4's rows follow the grammar `memory/project/trace-waiver.txt` writes, and the records go
through `tools/memory-tree/build_records.py`'s red-fix door. `python tools/codebase-map/reuse_lookup.py
"a selftest fixture copies a sibling kit beside the kit under test"` ranked `resolve_kit_dir`,
`kit_dir` and fixture builders, none a fixture that lays out a sibling kit, so no shared helper fits
beyond the copied line. The recall probe returned this build's brief and the held-red asks
`TOOL-aHomedAnchor-8` and `TOOL-dRetiredFork-26`, neither a fix for these reds.

S6 reuses the environment of the file's own git arms
(`tools/codebase-map/selftest.py#test_baseline_additions_from_git`). `python
tools/codebase-map/reuse_lookup.py "a selftest fixture makes a git repository with one commit under
an isolated git config"` ranked `run_git`, `run_fixture_git` and `write_commit`, each in another
kit, and the map kit is copy-installed, so no existing seam fits beyond the in-file form. S7 reuses
the predicate the drift kit resolves the grammar kit by, and S8 extends the fixture mode's own copy
tuple.

Recall terms used: `python tools/memory-recall/query.py "how does a selftest fixture lay out the memory-tree kit a kit requires" --terms "held selftest red-fix codebase-map drift-audit coverage_join waiver ledger row fixture"`
