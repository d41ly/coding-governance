# TOOL-dFullSatchel-2 — an arm of the policy check reds a list naming the reader and only some of the modules it imports

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base 45493d9c · streams tooling · order 2 · closes TOOL-dKeptSession-11

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dFullSatchel-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dFullSatchel-1-agent-ledger.md) | log | TOOL-dFullSatchel-1 TOOL-dFullSatchel-3 |
| [2026-12-24-build-TOOL-dFullSatchel-2-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dFullSatchel-2-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dFullSatchel-2-deviation-1.md](../build/2026-12-24-build-TOOL-dFullSatchel-2-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-dFullSatchel-2-deviation-2.md](../build/2026-12-24-build-TOOL-dFullSatchel-2-deviation-2.md) | deviation | — |
| [2026-12-24-build-TOOL-dFullSatchel-2-deviation-3.md](../build/2026-12-24-build-TOOL-dFullSatchel-2-deviation-3.md) | deviation | — |
| [2026-12-24-prompt-TOOL-dFullSatchel-1-brief.md](../prompts/2026-12-24-prompt-TOOL-dFullSatchel-1-brief.md) | research | TOOL-dFullSatchel-1 |
| [2026-12-24-prompt-TOOL-dFullSatchel-2-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dFullSatchel-2-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dFullSatchel-2-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dFullSatchel-2-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dFullSatchel-2-fold.md](../prompts/2026-12-24-prompt-TOOL-dFullSatchel-2-fold.md) | research | — |
| [2026-12-24-review-TOOL-dFullSatchel-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dFullSatchel-1-closing-diff-round1.md) | diff-review | TOOL-dFullSatchel-1 |

<!-- /gen:spec-records -->

## 1. Goal

`policy.py` imports `budgets.py` and `presets.py` to judge a committed policy file, so a kit copy
typed without one of them refuses every read. This unit adds one arm to the policy check that reds a
tracked statement naming the reader and some, not all, of the modules it imports. The next short list
then fails at the bar, not in a held suite on the daily job.

## 2. Scope (IN)

- **S1** — `arm_kit_copies` in `tools/policy/check_policy.py`, with its row in `ARMS`. It reds each
  statement of the tracked code that names `policy.py` and at least one, not all, of the reader's
  modules. One finding per statement, keyed `<file>:<line>`, names the modules left out. Observed by
  AC1, AC2 and AC5.
- **S2** — `derive_reader_modules` in the same file answers the modules from the reader's own import
  statements, never from a typed list. Where it answers fewer than two the arm prints a finding, since
  no list can then name some and not all. Observed by AC4.
- **S3** — `derive_code_files` takes `tests=False`. The new arm passes `True`, so it reads the
  self-tests, where most of the copies live. The arms that call it today keep their population.
  Observed by AC1 and AC3.
- **S4** — The outcome case `kit-copies` in `CASES`, holding the short lists, the controls that must
  stay green and a reader importing one module. Observed by AC1, AC2 and AC4.
- **S5** — The arm's row in both tables of `tools/policy/README.md`, its sentence in the checker's
  module docstring, and one sentence in `help/policy.md` under "Check the file". Observed by AC6.

## 3. Non-goals (OUT)

- The short copies themselves. TOOL-dFullSatchel-1 completes the ones dSteadyBar did not.
- A waiver, an allow list or a switch for the arm. No tracked statement needs one (§4).
- A statement naming `policy.py` and neither module. `build_layout` in
  `tools/workflows/unattended-build.test.sh` and `seed_pv_policy` in `tools/govkit/selftest.py` are two,
  and both commit no policy file, so their reads import neither module.
- The policy kit's own directory. Its fixtures copy `READER_FILES`, which names both modules, and its
  other statements naming the reader beside one module are refusal texts, not lists.
- A change to how `policy.py` reads a missing module.
- A bump of `KIT_POLICY_VERSION`. The lander mints it.

### Edges

- **consumes-from** `TOOL-dFullSatchel-1` — its completed copies; without them the arm reds that
  unit's six files on the real tree
- **consumes-from** external — dSteadyBar's prepared landing 3ee136935d, merged into this branch at
  ad1e61389d. Without it the arm reds the four files that build mended. The owner ruled on 2026-12-24 not
  to wait for origin/main, so this branch lands after dSteadyBar and merges any later commit of it first

## 4. Design

`arm_single_reader` already scans the tracked code outside the kit line by line, through
`derive_code_files` (`tools/policy/check_policy.py#arm_single_reader`, `#derive_code_files`). The new arm
sits beside it and takes the same file selection. Two things differ. The selection skips every
self-test by `READER_SKIPPED`, and a copy list often runs over more than one line.

```python
def derive_reader_modules(reader):        # -> sorted file names, today budgets.py and presets.py
def scan_statements(path, text):          # -> (first line, text) per statement
def arm_kit_copies(repo, kit, reader=policy.__file__):
```

**The modules.** `derive_reader_modules` parses the reader with `ast` and walks the whole tree, since
`policy.py` imports both modules inside functions. A name counts when `<name>.py` sits beside the
reader. The reader is the module this checker runs, not a file under `kit`: the fixture's kit copy
holds no `policy.py`. The parameter exists for S4's one-module reader, as `arm_presets` takes its
`loader`.

**The statement.** In a Python file it is one logical line, read with `tokenize`, comments left out,
so a tuple over several lines is one statement. A logical line holding string tokens alone is a
docstring and is skipped. A Python file that does not tokenize is read as the other files are. In any
other file a statement is one line and each line it continues onto by a trailing backslash. A line
opening with one of `COMMENT_LEADS` where no statement is open is skipped.

**The match.** A file name matches as a whole name, `(?<![\w.-])<name>(?![\w-])`, so
`check_policy.py` is not `policy.py`. The finding reads:

```
<file>:<line>: names policy.py and budgets.py without presets.py, which policy.py imports too; copy the kit's *.py and *.toml by pattern, or name every module
```

**The population** is the count of files read, `<n> tracked code file(s), self-tests included, outside
<kit prefix>, the memory root and help/`. Its `empty` is `announce`: a tree with no tracked code is legal,
as `arm_mirror_readers` declares. The count of matching statements is not the population, because a tree
whose every copy is by pattern holds none and is the state wanted. The case in S4 is what shows the arm
can red. Fewer than two modules answers a population of 1, the reader itself, with the one finding naming
it and the count. A population of 0 would print two, since `run_arm` adds its own finding to a 0 that
carries one (`tools/policy/check_policy.py#run_arm`).

**The predicate over the real tree.** Read by a probe on 2026-12-24, each figure PINNED to that run:

| Revision | Files read | Statements hit | Files hit | Hits that are no kit list |
|---|---|---|---|---|
| 45493d9c, this branch's base | 541 | 23 | 10 | 0 |
| 3ee136935d, dSteadyBar's branch tip | 541 | 11 | 6 | 0 |

The six files of the second row are the six TOOL-dFullSatchel-1 completes. Of the 23 hits, 21 sit in
self-tests, so the arm over the selection as it stands would have read two of them.

**What it does not see**, stated in the arm's docstring: a list naming neither module, a list split
over several statements, a list of names without `.py`, a JavaScript or shell array over several
lines, and a shell list whose trailing comment names the module it leaves out.

### Inventory

New names, each a snake_case Python function under a verb this file already uses: `arm_kit_copies`,
`derive_reader_modules`, `scan_statements` and `run_kit_copies`. The case is `kit-copies`. The naming
gate is `lexicon naming predicates`.

### Files touched (estimate)

- `tools/policy/check_policy.py`
- `tools/policy/README.md`
- `help/policy.md`
- `memory/map/generated/symbols.json`, regenerated for the new functions
- `memory/builds/dFullSatchel/build/2026-12-24-build-TOOL-dFullSatchel-2-1-acceptance-ledger.md`
- `memory/builds/dFullSatchel/README.md`, `memory/LIVE.md` and `memory/backlog/TOOL.md`, the index
  generator's renders; the last changes because the close closes TOOL-dKeptSession-11

### Alternatives rejected

- `policy.py` and any second kit file as the trigger. Over 45493d9c it also hits a probe in
  `tools/push-main.test.sh` and a stub in `tools/runtime/supervise.py`, neither a copy.
- One physical line as the statement. It misses the list at line 407 of `.githooks/pre-push.test.sh` at
  45493d9c, which names the two files on two lines.
- `READER_FILES` as the module list. It is typed, so a module `policy.py` imports next would be missing
  from the arm too.
- A shared copy function for every fixture. The kits ship separately, so no kit's fixture may lean on
  another kit's library.

## 5. Production-readiness checklist

- security — N/A: the arm reads tracked files and writes nothing.
- perf / scale — one more pass over the files `arm_single_reader` reads, plus the self-tests; only a
  file whose text holds `policy.py` is split into statements.
- error / empty / loading states — no tracked code is announced; fewer than two modules is a finding; a
  file absent from the working tree is skipped, as in `arm_single_reader`.
- observability — the finding names the file, the line, the modules left out and the remedy.
- risks — the check ships, so an adopter's own short list reds its bar. The finding is true there: that
  copy already refuses any committed policy file. A message outside a comment naming the reader and one
  module would red too, and none exists today.
- testing — the `kit-copies` case, and the arm over this tree with a real short list put back.
- migration — N/A: no stored shape changes.
- user docs — S5: `help/policy.md`, and both arm tables of the kit's README.

## 6. Acceptance criteria

- **AC1** — When `python tools/policy/check_policy.py --fixture kit-copies` runs, the arm names each
  planted short list by its file, its first line and `presets.py`: a `cp` over two lines in a
  `*.test.sh`, and a Python tuple over several lines whose comment names `presets.py`. No line holds
  `WRONG`.
  Red when: the arm reads the selection without self-tests, or reads one physical line at a time.
- **AC2** — When `--fixture kit-copies` runs, the arm finds nothing over each control: a list naming
  both modules, a list naming neither, a copy by `*.py`, a comment, a docstring, and a list naming
  `check_policy.py` beside `budgets.py`. With the short lists untracked it finds nothing at all.
  Red when: the match takes part of a name, or a comment or docstring is read as a statement.
- **AC3** — When a `python -c` probe imports `check_policy` and calls `derive_code_files` over this
  repository, the default answer holds no path `READER_SKIPPED` matches, and the answer with
  `tests=True` also holds the unattended driver's self-test.
  Red when: the new parameter widens what the arms of today read.
- **AC4** — When `--fixture kit-copies` hands the arm a reader that imports one module beside it, the
  arm prints one finding naming that reader and the count.
  Red when: the arm announces, or reads green, over a reader it can hold no list to.
- **AC5** — When a `python -c` probe calls `run_arm` with the `arm_kit_copies` row over this
  repository, it answers no finding. With `tools/loop/review_bounds.py` holding its text at 45493d9c, it
  answers one, keyed at that file and the line of `POLICY_FILES`.
  Red when: a tracked list still leaves a module behind, or the arm passes the real short list.
  fixture: this branch with dSteadyBar and TOOL-dFullSatchel-1 merged; the file is put back after.
- **AC6** — When `grep -c "^| .arm_kit_copies. |" tools/policy/README.md` runs it prints 2, the second
  row's last column opens with `announce`, and `grep -c "part of the policy kit" help/policy.md`
  prints 1, the phrase kept on one line.
  Red when: the arm ships with no row, or the help page does not say what it refuses.

## 7. Gates

`policy check` · `policy fixtures` · `memory hygiene` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `kit version markers` · `docs` · `help page commands` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)`

The close runs the bar once. `policy fixtures` whole is a held suite and runs only on the owner's typed
`slow suites:`; until then it is named owed. Its `adopter-fresh-target` case joins the README's second
table to `ARMS`.

New arm: tools/policy/check_policy.py · covers AC1 AC2 AC4 · the `kit-copies` case, seen red with the arm's body answering no finding, then green · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, from the brief and the code at 45493d9c.
- rev-2 · 2026-12-24 · §3 Edges · §4 The population · §4 Files touched · folds, by the fold record
  `memory/builds/dFullSatchel/prompts/2026-12-24-prompt-TOOL-dFullSatchel-2-fold.md`, three records:
  `memory/builds/dFullSatchel/build/2026-12-24-build-TOOL-dFullSatchel-2-deviation-1.md`
  (editorial): a reader importing fewer than two modules is a population of 1, not 0;
  `memory/builds/dFullSatchel/build/2026-12-24-build-TOOL-dFullSatchel-2-deviation-2.md`
  (additive): the files touched also name the TOOL backlog shard;
  `memory/builds/dFullSatchel/build/2026-12-24-build-TOOL-dFullSatchel-2-deviation-3.md`
  (editorial): the unit is built over dSteadyBar's prepared landing, not over origin/main.

## 10. Reuse audit

The seam is `tools/policy/check_policy.py`, no scout record existing for this build: `ARMS` and `run_arm`
carry the arm, `derive_code_files` its file selection, extended by one parameter, `COMMENT_LEADS` its
comment rule, and `print_checks` its case. For reading a statement over several lines no existing seam
fits: `arm_single_reader` and `scan_reader_keys` match one line or a whole text, and
`derive_docstring_lines` answers docstring lines alone. The recall query answered TOOL-dSteadyHold-9 and
KICK-dKeptSession-49, which completed the policy kit's own copies, and no record of a check on copy lists.

Recall terms used: "Why do fixtures that copy the policy kit leave out a module policy.py imports, and has
a check on typed copy lists been considered?" --terms "READER_FILES MIRROR_KIT_FILES policy kit copy
fixture presets.py budgets.py arm_single_reader derive_code_files typed list import closure READER_SKIPPED
self-test"
