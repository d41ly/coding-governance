# TOOL-aDeferredReader-2 — the closing review's three mediums and one low, batched: the fixture puts back the import state it moves, AC1 is re-observed on one HEAD, and each carrier rule gets a sub-case that fails

**Status:** CLOSED · rev-3 · 2026-11-29 · node a · Tier-1 · base 9dcc07a9 · streams tooling · order 2 · ratified 2026-11-28

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-28-build-TOOL-aDeferredReader-2-1-acceptance-ledger.md](../build/2026-11-28-build-TOOL-aDeferredReader-2-1-acceptance-ledger.md) | journal | — |
| [2026-11-29-build-TOOL-aDeferredReader-1-agent-ledger.md](../build/2026-11-29-build-TOOL-aDeferredReader-1-agent-ledger.md) | log | TOOL-aDeferredReader-1 TOOL-aDeferredReader-3 |
| [2026-11-28-prompt-TOOL-aDeferredReader-2-1-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-2-1-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-2-2-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-2-2-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-2-3-builder.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-2-3-builder.md) | log | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-2-brief.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-2-brief.md) | research | — |
| [2026-11-28-prompt-TOOL-aDeferredReader-2-revision.md](../prompts/2026-11-28-prompt-TOOL-aDeferredReader-2-revision.md) | research | — |
| [2026-11-29-prompt-TOOL-aDeferredReader-2-1-spec-writer.md](../prompts/2026-11-29-prompt-TOOL-aDeferredReader-2-1-spec-writer.md) | log | — |
| [2026-11-29-prompt-TOOL-aDeferredReader-2-2-builder.md](../prompts/2026-11-29-prompt-TOOL-aDeferredReader-2-2-builder.md) | log | — |
| [2026-11-29-prompt-TOOL-aDeferredReader-2-revision-2.md](../prompts/2026-11-29-prompt-TOOL-aDeferredReader-2-revision-2.md) | research | — |
| [2026-11-29-review-TOOL-aDeferredReader-2-diff-review-round2.md](../reviews/2026-11-29-review-TOOL-aDeferredReader-2-diff-review-round2.md) | diff-review | — |
| [2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round4.md](../reviews/2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round4.md) | diff-review | TOOL-aDeferredReader-1 TOOL-aDeferredReader-3 |
| [2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round5.md](../reviews/2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round5.md) | diff-review | TOOL-aDeferredReader-1 TOOL-aDeferredReader-3 |
| [2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round6.md](../reviews/2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round6.md) | diff-review | TOOL-aDeferredReader-1 TOOL-aDeferredReader-3 |
| [2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3.md](../reviews/2026-11-30-review-TOOL-aDeferredReader-3-diff-review-round3.md) | diff-review | TOOL-aDeferredReader-1 TOOL-aDeferredReader-3 |

<!-- /gen:spec-records -->

## 1. Goal

Close items M1, M2, M3 and L1 of `2026-11-28-review-TOOL-aDeferredReader-1-diff-review-round1`, each
with the class-level fix its skeptic judged and the left-shift it names. The reader-coverage fixture
runners put `sys.modules` and `sys.path` back after every sub-case, and a new fixture arm fails a case
that leaves a memory-tree module bound outside the real kit. TOOL-aDeferredReader-1's AC1 is
re-observed with both checkers reading one pinned repository, on the lines derived from it.
`RC_DEFERRED` gains one sub-case per carrier rule and one for the multi-carrier line, each seen red
when its rule is dropped. Two bug classes gain the rules.

Rev-3 folds in items H1, M1, L1 and L3 of `2026-11-29-review-TOOL-aDeferredReader-2-diff-review-round2`,
each with the fix its skeptic judged sound. AC5 excludes the `arm_summaries` line, which the base
checker derives from its own checkout, and names the pinned clone its run needs. AC3 names what its
probe prints with the hold removed from `run_reader_carried`. S6's fix rule stops offering the
built-repository pointer as a full remedy, and S4 drops a stale docstring clause. Item L2 is the
acceptance ledger's AC2 bullet, which the main loop owns and corrects. The unit closes
again only after AC3 and AC5 are re-observed as rev-3 states them.

The tier is Tier-1 by `memory/guides/SESSION-KICKOFF.md`'s tier rule: the unit changes fixture code,
kit prose and two bug-class records. It changes no live arm's verdict, no kit contract, no template
rule and no second kit.

## 2. Scope (IN)

- **S1** — `read_import_state()` in `tools/policy/check_policy.py` returns a `contextlib.ExitStack`
  holding `unittest.mock.patch.dict(sys.modules)` and
  `unittest.mock.patch.object(sys, "path", list(sys.path))`. Its `close()` puts both back in full.
  Every entry evicted or rebound is restored, every module first imported since is popped, and
  `sys.path` is the list it was. Six runners take it once per sub-case, as
  `held = read_import_state()` just before the sub-case's `try:`, with `held.close()` first in that
  `finally:`. The six are `run_reader_carried` and `run_reader_deferred`, which call
  `build_carried_repo`, and `run_reader_coverage`, `run_reader_relocated`, `run_reader_declared` and
  `run_reader_quoted`, which call `build_reader_coverage_repo`. §4, "Why six runners", gives the
  evidence for the last four. Observed by AC3.
- **S2** — `run_fixture` gains the module-state arm. Before and after each case, of either kind, it
  takes `read_kit_modules(stems)`, which is `{name: __file__}` for each `sys.modules` entry named for a
  `*.py` file of the real memory-tree kit. `check_module_state(name, before, after, lib)` prints one
  WRONG line per module the case changed to a path absent from disk or outside `lib`. It
  returns `(1, 0)` or `(1, 1)`. After the loop, one summary line prints. §4 gives the predicate and
  the lines. Observed by AC4.
- **S3** — `RC_DEFERRED` grows from three sub-cases to ten. Each value becomes
  `(carries, in_tree, plant, disposed)`. `plant` is `None`, or a `(path, text, staged)` written in the
  working tree after the push, and `git add`-ed where `staged`. `disposed` is the tuple of carrier
  paths the disposition line must name, in printed order, or `()` for the finding.
  `run_reader_deferred` writes the plant and judges a disposed sub-case by an exact line of stdout. It
  records a `ValueError` as a WRONG `case <name>: raised` line. §4 gives the table. Observed by AC1
  and AC2.
- **S4** — The module docstring's `reader-coverage-deferred` paragraph
  (`tools/policy/check_policy.py@15146fe3:159`) names the plant and the exact-line judge. The
  docstrings of the six runners name the hold. `run_fixture`'s docstring names the module-state arm.
  `run_reader_deferred`'s docstring opens by saying a disposed sub-case prints the disposition
  naming the carriers its `RC_DEFERRED` entry lists. That replaces the clause "naming unit 2's spec"
  (`tools/policy/check_policy.py@24351f3a:4426`), which `carriers-both-deferred` contradicts. The
  later sentence on the order the fixture spells stays as it is. Observed by AC6.
- **S5** — The deferred-disposition paragraph of `tools/policy/README.md`
  (`tools/policy/README.md@78af5b58:660`) names, for each carrier rule it restates, the
  `reader-coverage-deferred` sub-case that reds without that rule, and names
  `carriers-both-deferred` for the sorted paths. This placement is §7 F1's resolution. Observed
  by AC6.
- **S6** — Two bug-class records gain their rules:
  - `memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md` gains a symptom bullet, a
    `## Where it bit` paragraph and a fix paragraph. Its `description` gains the form. Its
    `Eight ways` count is cut, not raised, because a typed count beside the list it counts is what
    `[derive]` refuses. The fix paragraph (`@5873f025:160`) says these things:
    - A criterion comparing a base run with a built run names what each run resolves HEAD to.
    - Pointing the base checker at the built repository fixes only the lines derived from the
      repository.
    - A line derived from the kit root, such as `arm_summaries`' compare base
      (`tools/policy/check_policy.py@24351f3a:510`), still resolves the checker's own checkout.
    - The criterion excludes such a line by name, or runs both checkers from one checkout.

    The `## Where it bit` paragraph (`@5873f025:118`) ends by recording that
    `TOOL-aDeferredReader-2`'s re-observation tripped its `arm_summaries` red-when, and that rev-3
    of its spec excluded the line. The paragraph spells the words "red-when tripped".
  - `memory/gotchas/rule-stated-with-no-check-that-fails.md` gains a `## Where it bit` paragraph and
    two fix bullets. Each rule a help page states for a check names the fixture sub-case that reds
    without that rule. A documented output order has a sub-case of at least two items, seen red
    with the ordering undone.

  `memory/gotchas/INDEX.md` is regenerated with `python tools/memory-tree/gotchas.py --write`.
  Observed by AC6.
- **S7** — TOOL-aDeferredReader-1's AC1 is re-observed, as AC5 states, and recorded in this unit's
  acceptance ledger. That spec is not revised: it closes before this unit is built and stays frozen.
  Observed by AC5.
- **S8** — `memory/map/generated/symbols.json` is regenerated with
  `python tools/codebase-map/gen_map.py --write`, because S1 and S2 mint three functions. Observed by
  AC7.

## 3. Non-goals (OUT)

- Changing the disposition, its printed line or which keys it disposes. `check_reader_coverage` and
  `read_key_carriers` are edited only as AC2's staged breaks, which are reverted.
- Building `gov_map.py` or `gen_atlas.py`. Editing `tools/policy/catalogue.toml`,
  `tools/policy/presets.toml` or `tools/policy/unsummarised-keys.txt`.
- Changing how landed owners or the landed revision are derived.
- `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`.
- The `kit-root-threaded` bypass in a full run, which TOOL-aDeferredReader-1 §3 hands to a follow-up.
  S1 restores state after each sub-case. It does not change what a sub-case imports from before it
  runs. Threading `repo` into `arm_summaries`' compare base is the same follow-up, so AC5 excludes
  that line rather than making it equal.
- The left-shift record checks closing review round 2 proposes under `memory hygiene`. Each is a
  new gate.
- The dBoundRoles keys the landing tree still finds, which are TOOL-aDeferredReader-3's.
- Revising TOOL-aDeferredReader-1's spec or ledger. S7's observation is this unit's.
- A gate refusing a ledger line that records a tripped red-when beside a pass. The review's M2 names
  it, but the brief's item 2 does not, and it is a new gate.
- Fingerprinting `sys.path`, or modules of kits other than memory-tree. §4 states what the arm does
  not check.
- `help/policy.md`. No user-facing behaviour changes, so `[docs]` asks nothing of it. §7 F1's option A
  would edit it.

## 4. Design

### The hold

```python
def read_import_state():
    """-> an ExitStack whose close() puts sys.modules and sys.path back as they stand now:
    every entry evicted or rebound restored, every module first imported since dropped."""
    held = contextlib.ExitStack()
    held.enter_context(unittest.mock.patch.dict(sys.modules))
    held.enter_context(unittest.mock.patch.object(sys, "path", list(sys.path)))
    return held
```

`patch.dict` clears the dict and updates it from its copy on exit. That is the full restore the brief
asks for, in the stdlib, and it is the shape `tools/loop/budget.py@bbd2735d:1339` already uses.
`patch.object(sys, "path", ...)` gives the sub-case a copy to mutate and rebinds the original list on
exit. So `load_tree_lib`'s `sys.path.insert` (`tools/policy/check_policy.py@15146fe3:1611`) and
`policy.load_design_lib`'s (`tools/policy/policy.py@fc5a665b:1266`) both land in the copy.
`import unittest.mock` joins the module's imports.

The eviction in `build_carried_repo` (`tools/policy/check_policy.py@15146fe3:4319`) stays. It is
what makes a sub-case import from its kit copy, so it still runs inside the hold. Every module the
sub-case then imports from the copy is dropped at `close()`, and each real-kit module it evicted is
put back.

### Why six runners

The brief names the two runners that call `build_carried_repo`. The class is wider. A probe run on
2026-11-28 imported `check_policy` alone and built `build_reader_coverage_repo(t, "landed-no-reader")`.
It then ran `check_reader_coverage` and removed the repository (PINNED, about 16 s). Afterwards
`sys.modules["design_lib"].__file__` named `<temp>/r/tools/memory-tree/design_lib.py`, which no
longer existed. The path is this:

1. TOOL-aDeferredReader-1 made `build_reader_coverage_repo` copy `design_lib.py` beside `tree_lib.py`
   (`tools/policy/check_policy.py@15146fe3:4140`).
2. A red sub-case reaches `read_key_carriers`, which calls `policy.load_design_lib(kit)` on the copy.
3. That puts the copy first on `sys.path` and runs `import design_lib`. Where `design_lib` is not
   yet in `sys.modules`, the copy answers.

`run_reader_relocated`, `run_reader_declared` and `run_reader_quoted` build their repositories with
the same builder. So S2's arm would red the first of the four that runs, and the brief's whole-suite
green needs S1 in all six.

No other in-process fixture copies a memory-tree module. The other copy site,
`build_legacy_repo`'s `LEGACY_FACTORY` files (`tools/policy/check_policy.py@15146fe3:3808`), is run
as a child process by `run_case_argv`. That is a reading of the code. The armed full run in §6 is
the observation.

### The module-state arm

```python
def read_kit_modules(stems):
    """{name: __file__} of each sys.modules entry named in `stems`, a `__file__`-less entry as None."""

def check_module_state(name, before, after, lib):
    """One WRONG line per module case `name` left bound to a path that no longer exists or whose
    directory is not `lib`, where `after` differs from `before`. -> (1, 1 if any else 0)."""
```

`run_fixture` resolves `lib = resolve_kit_dir("memory-tree", "tree_lib.py", KIT)` once, before the
loop, and takes `stems = {p.stem for p in Path(lib).glob("*.py")}`. A `LookupError` there prints
`policy-fixture: module-state · WRONG: <exc>, so no case was fingerprinted`, counts one wrong, and
the cases still run. Around each case, outcome and seeded alike, the loop takes `before` and `after`
and adds the case's `check_module_state` to `asserted` and `wrong`.

A module is blamed on the case when its `after` path is not `None`, differs from `before`, and either
fails `os.path.exists` or has a directory that is not `lib`. The comparison is
`os.path.normcase(os.path.abspath(...))`, so a case-folded drive letter is not a difference.
`before` is taken fresh for each case, so a leak is blamed once, on the case that made it. The lines
are these:

```text
policy-fixture: module-state · WRONG: <case> left <module> at <posix path>, which no longer exists
policy-fixture: module-state · WRONG: <case> left <module> at <posix path>, outside <lib posix>
policy-fixture: module-state · <n> case(s) fingerprinted, <w> left a kit module outside <lib posix>
```

The fingerprint is not shared with what it guards. It reads `__file__` and the disk, while the hold
copies objects, so a hold that restored the wrong objects would still red here.

The arm does not check these things:

- `sys.path` left longer, or reordered.
- A module of another kit, the policy kit's own included.
- A leak between two sub-cases that the case itself undoes before it ends.
- A module rebound from one real-kit object to another.
- What a child process imports.
- A `sys.modules` entry whose value is `None` or has no `__file__`.

### The ten sub-cases

`U1` and `U2` stand for `RC_UNIT_SPEC.format(1)` and `RC_UNIT_SPEC.format(2)`. Two constants are
new. `RC_PARKED = RC_UNIT_HEADER.format(3, "DEFERRED") + RC_CARRIES` is a DEFERRED spec carrying the
key. `RC_MALFORMED = "**Carries:** node:policy-key.\n"` fails `design_lib.CARRY`, whose node form
needs one non-space character after the dot (`tools/memory-tree/design_lib.py@0a82987f:121`).

```python
RC_DEFERRED = {
    "carrier-deferred": ((2,), None, None, (U2,)),
    "carrier-inprogress": ((2,), "INPROGRESS", None, ()),
    "carrier-mixed": ((1, 2), None, None, ()),
    "carrier-untracked": ((), None, (RC_UNIT_SPEC.format(3), RC_PARKED, False), ()),
    "carrier-unmatched-name": ((), None, (RC_FOLDER + "/spec/notes.md", RC_PARKED, True), ()),
    "carrier-fenced": ((), None, (U2, RC_UNIT_HEADER.format(2, "DEFERRED") + "```\n" + RC_CARRIES + "```\n", False), ()),
    "carrier-malformed": ((2,), None, (U2, RC_UNIT_HEADER.format(2, "DEFERRED") + RC_CARRIES + RC_MALFORMED, False), (U2,)),
    "carrier-unparsed-header": ((2,), "PARKED", None, ()),
    "carrier-other-build": ((), None, ("memory/builds/bOther/spec/2026-10-23-spec-TOOL-bOther-1.md", RC_PARKED, True), ()),
    "carriers-both-deferred": ((1, 2), None, (U1, RC_UNIT_HEADER.format(1, "DEFERRED") + RC_CARRIES, False), (U1, U2)),
}
```

Every sub-case builds `carried-landed`, so the landed revision L and the owner's landing do not
change. Each plant is written after the push, so L never holds it. A staged plant is in the index,
which `ls-files` lists, and nowhere in L. `carrier-unparsed-header` reuses `in_tree`:
`**Status:** PARKED · ...` matches no `tree_lib.HDR_RE` token
(`tools/memory-tree/tree_lib.py@91a78b6a:598`, over `STATUS_TOKENS` at `:32`), so the token is
`None`.

Each new sub-case's plant is the key's only carrier, so dropping its rule flips its verdict:

| Sub-case | The rule, as `help/policy.md@39bd764f:344` and the README state it | Want |
|---|---|---|
| `carrier-untracked` | only tracked specs count | finding |
| `carrier-unmatched-name` | a spec is a file `build_spec_file_re` matches | finding |
| `carrier-fenced` | a carry line inside a fence carries nothing | finding |
| `carrier-malformed` | a malformed carry line carries nothing, and refuses nothing | disposed, `U2` |
| `carrier-unparsed-header` | a header that does not parse leaves the finding | finding |
| `carrier-other-build` | a spec of another build carries nothing | finding |
| `carriers-both-deferred` | the paths print sorted, joined by `, ` | disposed, `U1, U2` |

A disposed sub-case holds when there is no finding and `told.splitlines()` contains exactly
`f"reader coverage: {RC_KEY} (owner {RC_OWNER}) has no reader, and every spec carrying it is DEFERRED: {', '.join(disposed)}"`.
The fixture spells the order in `disposed` and never sorts it, so it shares no state with the
`sorted` it guards. Line equality, not `in`, is what makes a third path a failure. The finding
sub-cases keep today's judge (`tools/policy/check_policy.py@15146fe3:4393`). Every sub-case still
needs `n == 1`. A `ValueError`, the base of `design_lib.DesignRefusal`
(`tools/memory-tree/design_lib.py@0a82987f:148`), is caught beside the `policy.Refusal` arm. So
AC2's `strict=True` break prints a WRONG case line and does not stop the run.

### Rollout

The change lands as one commit. Nothing is switched, because no live arm changes. Before code, the
main loop runs the armed full suite (§6). If that run names a case outside the six runners, the case
is an M2 amendment: a rev of this spec adds that runner's hold, then code.

### Inventory

| Minted | Kind | Cell |
|---|---|---|
| `read_import_state` | function, `tools/policy/check_policy.py` | `py.function`, lexicon `OK` (2026-11-28) |
| `read_kit_modules` | function, same file | `py.function`, lexicon `OK` (2026-11-28) |
| `check_module_state` | function, same file | `py.function`, lexicon `OK` (2026-11-28) |
| `RC_PARKED`, `RC_MALFORMED` | module constants | no declared cell (`py.constant` is undeclared) |
| the seven sub-case names in the table above | fixture sub-case names | none |
| `module-state` | fixture output label | none |

### Files touched (estimate)

- `tools/policy/check_policy.py`
- `tools/policy/README.md`
- `memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md`
- `memory/gotchas/rule-stated-with-no-check-that-fails.md`
- `memory/gotchas/INDEX.md`, regenerated as S6 states
- `memory/map/generated/symbols.json`, regenerated as S8 states

## 5. Acceptance criteria

The literals AC3 and AC5 run are spelled whole in the two fenced blocks after the list. `$S` is a
scratch directory outside the repository.

- **AC1** — `python tools/policy/check_policy.py --fixture reader-coverage-deferred > $S/deferred.out`
  exits 0, and `grep -c WRONG $S/deferred.out` prints `0`.
  `grep "^policy-fixture: reader-coverage-deferred · case " $S/deferred.out` prints ten lines, in
  `RC_DEFERRED`'s order. `carrier-deferred`, `carrier-malformed` and `carriers-both-deferred` read
  `green`, and the other seven read `red`. The file also holds
  `policy-fixture: module-state · 1 case(s) fingerprinted, 0 left a kit module outside <lib>`.
  Red when: a new sub-case's plant is not built, so its case line reads `not built` or `refused`, or a
  disposed sub-case's line is not exact.
  cost: about 4 minutes, from TOOL-aDeferredReader-1 AC3's lone run of ten sub-cases on the same
  builder (PINNED there, 2026-11-28), plus the re-imports S1 adds.
- **AC2** — Each break in the table below is staged alone in the built
  `tools/policy/check_policy.py`, uncommitted. Under each break, AC1's command exits 1, and the named
  sub-case's line in `$S/deferred.out` holds `WRONG`. The break is then reverted.
  Red when: a sub-case stays green under its break. Its plant then never reaches the rule, which is
  the fixture-passes-by-finding-nothing class.
  cost: seven lone runs, about 30 minutes in all.

  | Break | Sub-case that reds |
  |---|---|
  | `read_key_carriers` lists `Path(repo, root, "builds", owner, "spec").rglob("*.md")` from disk, POSIX-relative to `repo`, in place of `ls-files` | `carrier-untracked` |
  | `read_key_carriers` drops `and is_spec(p)` (`tools/policy/check_policy.py@15146fe3:734`) | `carrier-unmatched-name` |
  | `parse_binding_lines` is handed `text` with every line opening with three backticks removed | `carrier-fenced` |
  | `strict=False` becomes `strict=True` (`:740`) | `carrier-malformed`, as `case carrier-malformed: raised` |
  | the token stored is `read_spec_token(tree_lib, text) or "DEFERRED"` (`:739`) | `carrier-unparsed-header` |
  | the `ls-files` pathspec is `f"{root}/builds/"` (`:732`) | `carrier-other-build` |
  | `sorted(held)` becomes `held` (`:1056`), and `read_key_carriers` walks `reversed(paths.split("\0"))` | `carriers-both-deferred` |

- **AC3** — The probe in the first fenced block below runs `run_reader_carried`,
  `run_reader_deferred` and `run_reader_coverage` in one process. It prints `import state: equal`
  and three `wrong 0` lines.
  Red when: `held = read_import_state()` and its `close()` are removed from `run_reader_coverage`, so
  the probe prints `import state: differs` and names `design_lib`. Or the same removal is made from
  `run_reader_carried` instead. That leaves `tree_lib` bound to the carried repository's removed kit
  copy, and the probe prints no `import state:` line. It exits non-zero with a traceback through
  `run_reader_coverage` and `build_reader_coverage_repo`, ending in `FileNotFoundError` naming a
  `tools/memory-tree/tree_lib.py` under a removed `pol-` temp directory. The copy reads
  `load_tree_lib().__file__` (`tools/policy/check_policy.py@24351f3a:4155`) and
  `shutil.copyfile` raises (`:4158`). `run_reader_coverage` catches only
  `subprocess.CalledProcessError` and `policy.Refusal` (`:4182`, `:4185`), so the error ends the probe. AC4
  observes the same removal in the module-state arm's words.
  cost: about 12 minutes, the three cases' lone times summed.
- **AC4** — `python tools/policy/check_policy.py --fixture reader-coverage-carried > $S/carried.out`
  exits 0. `grep "^policy-fixture: module-state · " $S/carried.out` prints one line,
  `policy-fixture: module-state · 1 case(s) fingerprinted, 0 left a kit module outside <lib>`.
  Red when: the hold is removed from `run_reader_carried`, which is the runner as `dbb85e5e7` built it.
  The run then exits 1 and prints
  `policy-fixture: module-state · WRONG: reader-coverage-carried left <module> at <path>, which no longer exists`,
  for `tree_lib` at least. With the hold removed and `remove_repo(t)` also removed from that
  runner's `finally`, the line ends `, outside <lib>` instead.
  cost: about 4 minutes a run, three runs.
- **AC5** — The second fenced block below re-observes TOOL-aDeferredReader-1 AC1 with both checkers
  reading one pinned repository. First, `git diff --quiet 9dcc07a99 HEAD -- tools/policy/catalogue.toml tools/policy/unscanned-readers.txt tools/memory-tree/`
  exits 0, so the base checker reads the same catalogue, list and memory-tree kit as the built one.

  The run needs a pin. The live `origin/main` has moved past `9dcc07a99`, which is what moved the
  first rev-2 run's output: the ledger's AC5 bullet records 13 findings at `03ef4e6c0`. So the block
  makes `$S/pin`, a `git clone --shared` of the built commit, and sets its `origin/main` to
  `9dcc07a99` and its `origin/HEAD` to name `origin/main`. `derive_landed_revision` reads
  `refs/remotes/<remote>/<branch>`, the branch `origin/HEAD` names
  (`tools/policy/policy.py@24351f3a:522`), so without the `origin/HEAD` line a clone of this
  worktree reads its branch instead. `$S/base` is a worktree of `$S/pin` at `9dcc07a99`, so it
  shares those refs. Both checkers read `$S/pin` as their repository. The block clears
  `GOV_REMOTE` and `GOV_DEFAULT_BRANCH`, which would move the remote and the branch
  (`tools/policy/policy.py#resolve_remote`). It reads only committed state.

  Every line this criterion compares is derived from `$S/pin`. In both runs HEAD resolves to the
  built commit, the sha the block's `built` field prints, and the landed revision to `9dcc07a99`.
  The other inputs `check_reader_coverage` reads from the kit root are the three the `inputs equal`
  diff pins.

  The `arm_summaries` line is excluded. It is derived from the kit root: `arm_summaries` calls
  `policy.resolve_compare_base(kit)` (`tools/policy/check_policy.py@24351f3a:510`), so the base
  checker resolves its own checkout `$S/base`, whose HEAD is `9dcc07a99`. It prints
  `(origin/main tip)` where the built run prints `(merge-base of HEAD and origin/main)`. A probe
  calling `policy.resolve_compare_base` and `policy.derive_landed_revision` in such a clone
  printed exactly that split, with both landed revisions `9dcc07a99` (PINNED, 2026-11-29). The
  line is left to the `kit-root-threaded` follow-up §3 names.

  The base run exits 1 and the built run exits 0. The `diff` of the two filtered files prints
  exactly four `<` lines and four `>` lines:
  - `<`: `policy-check: arm_reader_coverage · 3 finding(s) · ` and its rest, and the three
    `  reader coverage: <key> (owner dTotalRecall, landed at <rev8>) has no reader` lines for
    `help.atlas`, `memory.map-budget` and `memory.map-overflow`;
  - `>`: the three `reader coverage: <key> (owner dTotalRecall) has no reader, and every spec carrying it is DEFERRED: <path>`
    lines, `help.atlas` naming `memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-26.md`
    and the other two naming `memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-14.md`,
    then `policy-check: arm_reader_coverage · 0 finding(s) · ` with the same rest as the `<` line.

  This compares only the `reader coverage` lines and the `arm_reader_coverage · ` line. It does not
  check that any other line of the two runs is equal, the `arm_summaries` line among them.
  Red when: the block's `origin/main` field prints a sha other than `9dcc07a99`'s, or its `pinned`
  field differs from its `built` field, so the runs read an unpinned repository; a fifth line moves
  on either side; a path is not the key's carrier; the base run exits 0; or the built run exits
  non-zero.
  fixture: the built commit in a pinned clone. The keys and their carriers are PINNED by
  `grep -rn "node:policy-key\." memory/builds/dTotalRecall/spec/` (2026-11-28).
  cost: two full checker runs. The brief records the `policy check` leg over its 120 s ceiling (DERIVED from `tools/gate-legs.json@260c23c1:1600`) on
  this host.
- **AC6** — For each of the seven new sub-case names, `grep -c "<name>" tools/policy/README.md` prints
  at least `1`. Each hit sits in the paragraph that opens at `tools/policy/README.md@78af5b58:660`.
  `grep -n "resolve HEAD to\|resolves HEAD to" memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md`
  prints a line under `## Symptom` and a line under `## The fix`.
  `grep -n "TOOL-aDeferredReader-1" memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md memory/gotchas/rule-stated-with-no-check-that-fails.md`
  prints a line in each file under `## Where it bit`.
  `grep -n "sub-case that reds\|at least two" memory/gotchas/rule-stated-with-no-check-that-fails.md`
  prints two lines under `## The fix`. `python tools/memory-tree/gotchas.py --check` exits 0.
  `grep -n "read_import_state\|module-state" tools/policy/check_policy.py` names the module
  docstring, the six runners and `run_fixture`.
  `grep -n "kit root\|kit-root" memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md`
  prints a line under `## The fix`, and `grep -n "red-when tripped"` over the same file prints a line
  under `## Where it bit`. `grep -c "naming unit 2's spec" tools/policy/check_policy.py` prints `0`,
  and `grep -n "carriers its .RC_DEFERRED. entry lists" tools/policy/check_policy.py` prints one
  line inside `run_reader_deferred`'s docstring.
  Red when: a rule lands only in `## Where it bit`; the index is stale after a `description` or
  anchor change; a docstring is not updated; or the fix paragraph still offers the base checker
  pointed at the built repository as the whole remedy.
- **AC7** — `grep -c '"id": "read_import_state"' memory/map/generated/symbols.json` prints `1`. So do
  the same greps for `read_kit_modules` and `check_module_state`.
  Red when: the map is not regenerated, which the pre-commit freshness test also refuses.

The AC3 probe, run from the repository root:

```python
import sys
sys.path.insert(0, "tools/policy")
import check_policy as cp
cp.init_owned_tempdir()
modules, path = dict(sys.modules), list(sys.path)
for run, name in ((cp.run_reader_carried, "reader-coverage-carried"),
                  (cp.run_reader_deferred, "reader-coverage-deferred"),
                  (cp.run_reader_coverage, "reader-coverage")):
    print(name, "wrong", run(name)[1])
moved = sorted(n for n in set(sys.modules) | set(modules) if sys.modules.get(n) is not modules.get(n))
same = not moved and sys.path == path
print("import state:", "equal" if same else f"differs: {moved}, path equal {sys.path == path}")
```

The AC5 commands, run from the built worktree's root:

```bash
unset GOV_REMOTE GOV_DEFAULT_BRANCH
git diff --quiet 9dcc07a99 HEAD -- tools/policy/catalogue.toml tools/policy/unscanned-readers.txt tools/memory-tree/; echo "inputs equal=$?"
git clone -q --shared --no-checkout . "$S/pin"
git -C "$S/pin" checkout -q --detach "$(git rev-parse HEAD)"
git -C "$S/pin" update-ref refs/remotes/origin/main 9dcc07a99
git -C "$S/pin" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
git -C "$S/pin" worktree add -q --detach "$S/base" 9dcc07a99
echo "built $(git rev-parse HEAD) pinned $(git -C "$S/pin" rev-parse HEAD) origin/main $(git -C "$S/pin" rev-parse origin/main)"
cd "$S/pin"
python "$S/base/tools/policy/check_policy.py" --repo . > "$S/base.out"; echo "base exit=$?"
python tools/policy/check_policy.py > "$S/built.out"; echo "built exit=$?"
grep -E "reader coverage|arm_reader_coverage · " "$S/base.out" > "$S/base.rc"
grep -E "reader coverage|arm_reader_coverage · " "$S/built.out" > "$S/built.rc"
diff "$S/base.rc" "$S/built.rc"
cd - > /dev/null
rm -rf "$S/base" "$S/pin"
```

## 6. Gates

`policy check` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/policy/check_policy.py · covers AC1 AC2 · the seven new `reader-coverage-deferred` sub-cases, each red under its AC2 break run alone, then green restored · none

New arm: tools/policy/check_policy.py · covers AC4 · the module-state arm, red with the hold removed from `run_reader_carried`, as `dbb85e5e7` built it, run alone; then green as the whole `policy fixtures` suite in one process, which is the brief's whole-suite observation · none

## 7. Open questions

- **F1 — Where does each carrier rule name the sub-case that reds when it is dropped?** RESOLVED
  (owner, 2026-11-28): B, the owner's answer "B: tools/policy/README (Recommended)" in
  `2026-11-28-prompt-TOOL-aDeferredReader-2-revision`. The README's deferred-disposition paragraph
  names each rule's sub-case and the help page is unchanged, so S5, §3, AC6 and §6 stand as written.
  The fork as rev-1 put it: the brief's
  item 3 gives the bug class the rule "each rule a help page states for a check names the sub-case
  that reds when the rule is dropped". It does not say where the name is written. `help/policy.md`
  names no fixture case anywhere: `grep -n "fixture" help/policy.md` prints nothing (2026-11-28).
  `tools/policy/README.md` restates the same rules at `:660` and lists fixture cases at `:675`.
  - A. Each rule sentence in `help/policy.md@39bd764f:344` names its sub-case. That is the review's
    literal wording, but it puts internal fixture names on a user page that holds none, and it owes
    the `docs` and `help page commands` legs.
  - B. The README's paragraph at `:660` names each rule's sub-case, as S5 states. The help page is
    unchanged. The bug-class rule then reads "names, where the check's kit restates the rule, the
    sub-case that reds".
  - C. Both A and B.
  - Recommendation: B. The kit README is where this kit already names its fixture cases and where a
    reviewer of the check reads, and it adds no user-facing text and no leg. If A or C is picked,
    S5, the §3 bullet on `help/policy.md`, AC6 and the §6 leg line follow in a rev.

## 8. Revision log

- rev-1 · 2026-11-28 · initial draft.
- rev-2 · 2026-11-28 · §7 · The owner resolved F1 as B in
  `2026-11-28-prompt-TOOL-aDeferredReader-2-revision`, so the header gains its `ratified` pointer.
  S5 and §3 cite the fork as §7 F1, the section it sits in, where rev-1 wrote §8. No other text
  changes.
- rev-3 · 2026-11-29 · §1 · S4 · S6 · §3 · AC3 · AC5 · AC6 · The round-2 fix pass folds in H1, M1,
  L1 and L3 of `2026-11-29-review-TOOL-aDeferredReader-2-diff-review-round2`. AC5 excludes the
  `arm_summaries` line by name, as derived from the kit root and left to the `kit-root-threaded`
  follow-up, and runs in a `--shared` clone with `origin/main` pinned to `9dcc07a99`. Its first
  red-when and its one-HEAD sentence are restated to match. AC3's red-when for `run_reader_carried`
  names the `FileNotFoundError` the probe dies with. S6's fix paragraph and `## Where it bit`
  paragraph are restated as H1 asks, and S4 replaces the stale clause of `run_reader_deferred`'s
  docstring. AC6 gains the greps for both. §1 and §3 record the fold and its non-goals. L2 is the
  ledger's, the main loop's to correct, so no text here moves for it.

## 9. Reuse audit

`python tools/codebase-map/reuse_lookup.py "snapshot and restore the interpreter's imported modules and import path around a fixture sub-case"`
named no import-state seam. Its candidates were fixture builders and path resolvers, among them
`run_fixture_git`, `build_fixture` and `read_policy_modules` of `tools/loop/floor.py`. The last
evicts one module and restores nothing. A search of `tools/` for a `sys.modules` snapshot found
`tools/loop/budget.py@bbd2735d:1339`, which holds `unittest.mock.patch.dict(sys.modules)` and
`patch.object(sys, "path", ...)` in a `contextlib.ExitStack`. S1 reuses that stdlib shape as one
helper for the six runners, not six copies.

The other seams extended are `run_reader_deferred`, `RC_DEFERRED` and the `in_tree` argument of
`build_carried_repo`, which `carrier-unparsed-header` reuses unchanged; `RC_UNIT_HEADER`,
`RC_UNIT_SPEC` and `RC_CARRIES`; `print_checks`; and the `(assertions, wrong)` contract `run_fixture`
already sums for `check_guard_trace` and `check_guard_lines`. The bug-class records are extended in
place, not duplicated. `python tools/memory-tree/gotchas.py --for-paths tools/policy/check_policy.py`
selected `staged-break-substitutes-a-synthetic-value` and `fixture-passes-by-finding-nothing`. AC2's
breaks edit the shipped code, and each sub-case's break is what shows its plant reaches the rule.
Recall returned TOOL-dTotalRecall-59 and TOOL-dPolishedVitrine-9 beside this build's own records, and
neither argues against the design.

Rev-3 extends the same seams and mints nothing. AC5's pin reuses the `--shared` scratch-clone
recipe the acceptance ledger's AC5 bullet records, and the fixes reuse the review record's file and
line for each item.

Recall terms used: `--terms "sys.modules eviction kit copy fixture sub-case restore leak HEAD base built criterion seen red carrier"`
