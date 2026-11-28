# TOOL-aHeldSuite-1 — the codebase-map and drift-audit held self-tests green again, each red fixed at its cause

**Status:** INPROGRESS · rev-3 · 2026-11-28 · node a · Tier-1 · base 9dcc07a9 · streams tooling · order 1 · ratified 2026-11-28

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-28-prompt-TOOL-aHeldSuite-1-1-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-1-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-2-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-2-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-brief.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-brief.md) | research | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-divergence.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-divergence.md) | research | — |
| [2026-11-28-prompt-TOOL-aHeldSuite-1-revision.md](../prompts/2026-11-28-prompt-TOOL-aHeldSuite-1-revision.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`tools/codebase-map/selftest.py` and `tools/drift-audit/selftest.py` both exit 0 run directly. Each
of their reds at `origin/main` 9dcc07a99 is fixed where it was caused, by one kit line and three
fixture repairs, and each fix is recorded under the unit whose commit caused it.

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
- **S5** — Each of the four fix commits carries one `Red-fix: <leg>` trailer and owes one red-fix
  record, written by `build_records.py new red-fix` under the causing unit's build as the commit
  directly after its fix. Observed by AC6.

## 3. Non-goals (OUT)

- No change to `tools/memory-tree/coverage_join.py`, `tools/memory-tree/legacy_ledger.py`,
  `tools/lib/compare_base.py` or `tools/drift-audit/drift_report.py`. The kit code is right and the
  fixtures are stale, except item 1, where the kit line breaks the kit's own lint.
- Nothing under `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` or `tools/policy/`.
- No other held suite, no `GATE_SELFTESTS=1` bar, and no landing without the owner's explicit ask.
- No arm is added and none is loosened. S3's equality is stricter than the containment it stands
  for, and every arm keeps its label, so neither suite's executed count drops.
- A red in a drift-audit arm that runs only once S4 lets the suite past `test_backlog_ask_signals`
  is not one of the brief's four items. §7 F1 holds its disposition.
- The specs of the three causing units, which stay as they are; only their builds gain a record.
  The exception is each spec's generated `gen:spec-records` block, which a record commit's
  pre-commit render regenerates to list the new record, and which is never hand-edited.

## 4. Design

Every claim below was read at the base 9dcc07a99, where the three files are blobs
`tools/codebase-map/map_lib.py@50f0bb5207fc8fc7accb31b7b58013e289218d75`,
`tools/codebase-map/selftest.py@6bfe7f23976c11c281569a0876afcf81dc650133` and
`tools/drift-audit/selftest.py@360d1f5f40bbae546328b008f026dd26c0b08a45`. Each cause was
attributed with `git log -S` on the failing line, and AC5 observes each attribution.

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

### The commits and their records

| Commit | Item | Paths | `Red-fix:` leg | Record under |
|---|---|---|---|---|
| 1 | 1 | `tools/codebase-map/map_lib.py` | `codebase-map kit selftest` | `memory/builds/dTotalRecall/build/`, unit `TOOL-dTotalRecall-13` |
| 2 | 2 | `tools/codebase-map/selftest.py` | `codebase-map kit selftest` | `memory/builds/dOrderedCharter/build/`, unit `PLAY-dOrderedCharter-19` |
| 3 | 3 | `tools/codebase-map/selftest.py` | `codebase-map kit selftest` | `memory/builds/dWitnessedBar/build/`, unit `TOOL-dWitnessedBar-16` |
| 4 | 4 | `tools/drift-audit/selftest.py` | `drift-audit selftest` | `memory/builds/dWitnessedBar/build/`, unit `TOOL-dWitnessedBar-16` |

Each fix commit names `TOOL-aHeldSuite-1` in its subject and carries its `Red-fix:` trailer beside
`Pass: none`, the inline lane's form (`memory/guides/UNATTENDED-PROTOCOL.md@d57347d0ffc2de016652d1006036bf822989b135:727`).
It fits the lane's limits the brief states: one path, no added path and no spec path. Its record is the next commit, written by
`python tools/memory-tree/build_records.py new red-fix --build <slug> --unit <id> --leg <leg>
--red-line <the FAIL line> --commit <fix sha> --rerun <probe command · result>`.

The record cannot wait for the close. Under `--staged`, check 31 grades HEAD alone and refuses a
commit on top of a `Red-fix:` HEAD whose record is not in the index (`memory/HYGIENE.md`, check 31).
So each `--rerun` is the builder's own probe of the fixed code for that item and its result, never a
suite arm called by name. Item 4's, for example, is `legacy_ledger.read_rows` over a file holding the
row `render_waiver_row` returns, reading 1 keyed and 0 refused. The AC1 to AC4 arm probes stay the
close's.

A record commit stages a memory path, so its pre-commit hook runs the hygiene leg's staged form,
renders the moved index on a check 9 refusal, and grades again (`.githooks/pre-commit`, the
memory-tree hygiene block). The main loop observed that hook run past 120 s, so a record commit is
run with a 600 s bound rather than killed at the default.

### Inventory

| Name | Kind | Where |
|---|---|---|
| `render_waiver_row(spec_rel, unit)` | function, new | `tools/drift-audit/selftest.py`, module level |

The name leads with `render`, which `.lexicon.conf` declares, checked with
`python tools/lexicon/lexicon.py --suggest render_waiver_row --as py.function` on 2026-11-28.

### What it does not check

- That a fixture sha names a commit: the reader grades the sha's shape only, so neither does S4.
- Whether any arm after `test_backlog_ask_signals` is red; that is F1, and the close's direct run
  is what shows it.

### Files touched (estimate)

`tools/codebase-map/map_lib.py`
`tools/codebase-map/selftest.py`
`tools/drift-audit/selftest.py`
`memory/builds/dTotalRecall/build/`
`memory/builds/dOrderedCharter/build/`
`memory/builds/dWitnessedBar/build/`
`memory/LIVE.md`
`memory/builds/dTotalRecall/README.md`
`memory/builds/dOrderedCharter/README.md`
`memory/builds/dWitnessedBar/README.md`
`memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-13.md`
`memory/builds/dOrderedCharter/spec/2026-10-23-spec-PLAY-dOrderedCharter-19.md`
`memory/builds/dWitnessedBar/spec/2026-10-25-spec-TOOL-dWitnessedBar-16.md`

The record commits' pre-commit render regenerates the last seven, and none is hand-edited. Each of
the three specs changes in its `gen:spec-records` block only.

### Alternatives rejected

- Loosening `test_kit_commits_to_abspath` to admit `map_lib.py`'s line: the arm's reason, a
  junctioned kit dir anchoring to the link target, holds for `_KIT_DIR` as for every other line.
- An optional `coverage_join` import in `map_lib.py`: `PLAY-dOrderedCharter-19` made the
  requirement deliberate, so the fixtures follow the kit.
- One fix commit per causing commit, items 3 and 4 together: the two fix different suites, so the
  commit would carry two `Red-fix:` legs and could not name one red line.

## 5. Acceptance criteria

Every command runs from the root of the tree it names, with these names set. Fixture directories go
under `$TEMP/hsf` and are fresh per run; probe output goes to the run's scratch directory `$S`.

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
S=<the run's scratch directory>
export PYTHONDONTWRITEBYTECODE=1
rm -rf "$TEMP/hsf"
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
# da_arms.py <fixture dir>    run from the root of the tree under test
import os, pathlib, sys
sys.path.insert(0, "tools/drift-audit")
import selftest as s
os.environ.update(GIT_AUTHOR_NAME="selftest", GIT_AUTHOR_EMAIL="selftest@example.com",
                  GIT_COMMITTER_NAME="selftest", GIT_COMMITTER_EMAIL="selftest@example.com",
                  GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")
d = pathlib.Path(sys.argv[1])
d.mkdir(parents=True)
for arm in (s.test_one_signal_matches_report, s.test_signals_can_move, s.test_backlog_ask_signals):
    arm(d)
print("FAILS", len(s.FAILS), *s.FAILS, sep="\n")
```

`da_arms.py` calls the arms in `main`'s order and sets the environment `main` sets; the first arm
derives the signal map `read_one_signal` reads. A raised exception ends it with a traceback.

- **AC1** — When `"$PY" "$S/cm_arm.py" "$TEMP/hsf/a1" test_kit_commits_to_abspath` runs at the
  branch head, it prints `test_kit_commits_to_abspath ok`.
  Red when: `_KIT_DIR` is spelled with `.resolve()` again, where it prints
  `test_kit_commits_to_abspath FAIL AssertionError` naming `map_lib.py:53`.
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
- **AC4** — When `"$PY" "$S/da_arms.py" "$TEMP/hsf/a4"` runs at the branch head, it exits 0 and its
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
  after the last record commit, it exits 0, and `git log --format=%s -4 --grep "^Red-fix:"` lists
  the four fix commits of §4 "The commits and their records".
  Red when: a fix commit has no record, where the join prints a `J1` line naming its sha and exits 1.

## 6. Gates

The close runs both suites directly and then the plain bar once. The legs below are those the files
touched keep green.

`codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `drift-audit selftest` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/codebase-map/selftest.py · covers AC1 AC2 AC3 · each item's break of AC1 to AC3 staged · none
New arm: tools/drift-audit/selftest.py · covers AC4 · a three-field waiver row, then a bare mkdir, staged · none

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

## 8. Revision log

- rev-1 · 2026-11-28 · initial draft, from the brief 2026-11-28-prompt-TOOL-aHeldSuite-1-brief.
- rev-2 · 2026-11-28 · §7 F1 RESOLVED by the owner, option (a) with (b) for a Non-goal file, from
  2026-11-28-prompt-TOOL-aHeldSuite-1-revision; nothing else changed.
- rev-3 · 2026-11-28 · S4 · S5 · §3 · §4 · AC4 · on the builder's divergence
  2026-11-28-prompt-TOOL-aHeldSuite-1-divergence: the waiver row's fifth field is `seeded` and
  `render_waiver_row` drops `note`, §4 names the `DISPOSITION_RE` check; Files touched lists the
  record commits' rendered paths and §3 exempts the causing specs' `gen:spec-records` block; each
  `--rerun` is the builder's own code probe, a record commit run with a 600 s bound.

## 9. Reuse audit

The seam for S2's e2e fixture is the memory-tree copy
`tools/codebase-map/selftest.py#test_shell_layer_needs_no_lexicon_kit` already makes, reused line
for line; S4's rows follow the grammar `memory/project/trace-waiver.txt` writes, and the records go
through `tools/memory-tree/build_records.py`'s red-fix door. `python tools/codebase-map/reuse_lookup.py
"a selftest fixture copies a sibling kit beside the kit under test"` ranked `resolve_kit_dir`,
`kit_dir` and fixture builders, none a fixture that lays out a sibling kit, so no shared helper fits
beyond the copied line. The recall probe returned this build's brief and the held-red asks
`TOOL-aHomedAnchor-8` and `TOOL-dRetiredFork-26`, neither a fix for these reds.

Recall terms used: `python tools/memory-recall/query.py "how does a selftest fixture lay out the memory-tree kit a kit requires" --terms "held selftest red-fix codebase-map drift-audit coverage_join waiver ledger row fixture"`
