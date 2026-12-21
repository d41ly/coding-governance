# TOOL-dGradedGrowth-3 — the positional readers split git's records on newline alone, a listed row that became a handed copy says so, and the refusal for a missing roles kit has an arm

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 4ee3c011 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dGradedGrowth-12-seen-red.md](../build/2026-12-20-build-TOOL-dGradedGrowth-12-seen-red.md) | log | TOOL-dGradedGrowth-12 |
| [2026-12-20-build-TOOL-dGradedGrowth-3-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dGradedGrowth-3-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dGradedGrowth-3-deviation-1.md](../build/2026-12-20-build-TOOL-dGradedGrowth-3-deviation-1.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-3-deviation-2.md](../build/2026-12-20-build-TOOL-dGradedGrowth-3-deviation-2.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-3-red-fix-1.md](../build/2026-12-20-build-TOOL-dGradedGrowth-3-red-fix-1.md) | red-fix | — |
| [2026-12-20-build-TOOL-dGradedGrowth-3-red-fix-2.md](../build/2026-12-20-build-TOOL-dGradedGrowth-3-red-fix-2.md) | red-fix | — |
| [2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md](../build/2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-17 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-brief.md) | research | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-prompt-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-prompt-writer.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-spec-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-spec-writer.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-fold.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-fold.md) | research | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-spec-brief.md) | research | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1.md](../reviews/2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1.md) | diff-review | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |

<!-- /gen:spec-records -->

## 1. Goal

The citation check reads git's output through three readers that do not agree on what a line is. One of
them dies with a traceback on a Unicode line break. The check also says a reference is "gone from the
tree" when the reference is still there and only its grading changed, and the refusal for a handoff with
no roles kit has never been run by a test. This unit gives every positional reader one record splitter,
gives the listed copy its own true line, and arms the refusal. It closes M3, L2 and M7 of the review
record `2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2`.

## 2. Scope (IN)

All three findings hold at BASE; §4 "What holds at BASE" gives the evidence. None is dropped.

- **S1** — `read_positional` in `tools/playbook/gov_tag.py` reads its hits through
  `tools/playbook/positional.py#read_git_grep`, in place of its own `git grep` and its own parse.
  Observed by AC1 and AC2.
- **S2** — `read_git_grep` reads git's bytes, decodes them, and splits on newline alone, so neither a
  Unicode break nor a lone carriage return cuts a record. A carriage return that ends a record stays off
  the line, as today. Observed by AC1 and AC2.
- **S3** — The two readers that join a file's own lines with git's line numbers, `read_handed_lines` and
  `read_grandfathered` in `tools/playbook/positional.py`, read the file through one helper that counts
  lines as git does. Observed by AC3.
- **S4** — A listed row whose path and reference are now a handed copy is a printed note naming the
  record the copy came from. It is not red and is not counted as stale. `positional.py shrink` still
  drops it. Observed by AC4 and AC5.
- **S5** — The plants and rows of `tools/playbook/positional.py#SELFTEST_ROWS` gain the three plants §4
  names, one for each finding. NOT OBSERVED by a criterion as a suite: the main loop observes each row
  red and then green at the close. AC1 and AC3 to AC6 run the same plants one at a time.
- **S6** — The refusal of `tools/playbook/tag_index.py#load_roles_lib` for a handoff with no roles kit
  installed has an arm, with a twin that holds no handoff and needs no kit. Its code does not change.
  Observed by AC6.
- **S7** — The docs: the **positional** bullet of `help/tags.md`, the positional paragraph of
  `tools/playbook/README.md`, and the docstring of `tools/playbook/positional.py`. Observed by AC7.
- **S8** — One class under `memory/gotchas/`: `str.splitlines` cuts a record of a tool's line-based
  output at a Unicode break. Its map claim joins `gotcha-classes` in `memory/map/features/playbook.md`.
  Observed by AC8.

## 3. Non-goals (OUT)

- No change to what a positional reference is, to which copies are handed, or to the list's grammar.
- No change to `tools/playbook/tag_index.py`. The arm of S6 patches the resolver its function imports.
- The JSON-lines readers outside the positional arm that split with `splitlines`. §4 names them and asks
  for them.
- `tools/playbook/edges.toml` belongs to another build and nothing here needs it.

### Edges

none

## 4. Design

### What holds at BASE

- **M3.** A probe put a tracked guide holding a section citation, then the character, then more text, in
  a scratch repository. `read_positional` raised `ValueError` for U+2028, U+0085, a form feed and a lone
  carriage return, and answered for a space. Through `read_git_grep` as it stands, the first three
  answer with both rows. The lone carriage return loses the rest of its record in silence, because the
  reader asks for text and Python translates the character into a newline. So the seam needs S2 before
  it can replace the parse.
- **L2.** `check_positional` prints one line, ending in "the reference is gone from the tree", for every
  listed row the graded population lacks, and the handed copies left that population with dFreeFlow's
  unit 15. The collected `handed` list is in scope there and is not asked.
- **M7.** No row or plant reaches the `except LookupError` of `load_roles_lib`. A probe patched
  `policy_value.resolve_kit_dir` to refuse the roles kit: the `positional-handed` plant then exited 2,
  and the `positional-new` plant, which holds no handoff, exited as it does with the kit.

### One reader

`read_positional` keeps its pattern and its `*.md` pathspec and calls `read_git_grep(root, <pattern>,
read_memory_root(root), ("*.md",), numbered=True)`. `read_git_grep` excludes one path, the positional
list, which is a text file that `*.md` never selects, so the population does not move. The two gave the
same 2138 keys (PINNED, 2026-12-20, this tree at BASE).

One behaviour changes. `read_positional` ignored git's exit code, so a failed `git grep` read as a tree
with no citations. The shared reader raises `TagError`, and the caller exits 2 naming git's words.

`read_git_grep` drops its text mode. It decodes the bytes as UTF-8 with replacement, splits on newline,
splits each record at its first two NULs, and removes one trailing carriage return from the line. The
old and new forms gave identical hits over this tree for the file:line, section and producer patterns,
36986, 3645 and 112 of them (PINNED, 2026-12-20).

### One count of a file's lines

```python
def read_tracked_text(root, path) -> str:
    """The working copy of `path` as git counts its lines: UTF-8 with replacement, CRLF read as LF, and no
    other break translated."""
```

`read_handed_lines` and `read_grandfathered` call it. Both look a line up by the number git printed, and
`pathlib`'s text mode turns a lone carriage return into a newline, so each one moves every later line of
that file by one. An old citation then reads as a new one. A handed copy reads as the handoff's own
citation once the shift is two: the handed range runs from a block's opening fence to its closing one, so
at a shift of one the copy still falls inside it. The other text reads of the module join no number with
git's, and stay.

### The listed copy

`check_positional` already splits the listed rows into those in the tree and those not. The second set
now splits again: a row whose path and reference appear in `handed` prints

```
positional — listed copy: <path> <ref> is now a copy handed from <record>; positional.py shrink drops the row
```

beside the `positional — handed:` lines, and never enters the findings. The rest keep the stale line and
stay red, and the summary's `stale` counts them alone. The row is harmless, since the source record is
graded and nothing in the repository is wrong, so a red here would only report a kit update (F1).
`run_shrink` needs no change: it keeps the rows the graded population holds, and a copy is not among
them.

A reference that is both copied in a handoff and cited by the same file outside every handed block is
still in the graded population, so its row is neither stale nor noted.

### The plants

| Plant | Fixture | Rows | Red on main |
|---|---|---|---|
| `positional-line-break` | a guide citing one section, then U+2028, then a second section; a guide with a lone carriage return between two; a handoff whose head holds one lone carriage return on each of two lines, so a translated read is off by two, and whose handed block copies a citation | exit 1; each of the four references unlisted once; the copy printed as handed at the line git counts | yes, `ValueError` |
| `positional-handed-listed` | the handoff of `positional-handed`, with a list that holds every graded row and the copied row | exit 0; the listed-copy note naming the record; `0 stale`; after `shrink`, no note and exit 0 | yes, the stale line and exit 1 |
| `positional-no-roles` | the same handoff, `policy_value.resolve_kit_dir` patched to refuse the roles kit and the cached loader cleared; its twin first, the fixture without the handoff | the twin exits 0; then exit 2 with `roles_lib.py` in the refusal | no; red with the handler removed, when the plant dies on `LookupError` |

`positional-handed`'s fixture writer becomes a function the second and third plants call, so the
handoff's layout is written once. The patch and the cache are restored in a `finally`.

### What the sweep found

`git grep -n 'splitlines()' -- tools/playbook` was read site by site for tool output addressed by line.
Besides `read_positional`, five readers split JSON lines that their producers print with
`ensure_ascii=False`, so a Unicode break inside a value cuts a row:

- `tools/playbook/tag_index.py#read_roles_rows` and `tools/playbook/tag_index.py#read_roles_tag_rows`. A
  probe with U+2028 in a role's front matter made the first refuse the role as "a line that is no row".
- `tools/playbook/record_extract.py#read_header_rows` and
  `tools/playbook/edge_grammar.py#read_verb_rows`.
- `tools/playbook/code_record.py`, its ctags reader, which drops the cut row in silence.

The remaining sites read messages, fixtures, rows of ids and object names, or text that the same
function splits and counts by one rule. The main loop files one ask in this build's `BACKLOG.md`: the
five readers above, split on newline through one helper, with an arm per reader.

### What this does not check

- That a handed copy equals its source, or that the list was written by the version that ran.
- A path holding a newline. `-z` prints it raw and the record is cut there, as today.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `read_tracked_text` | Python function | `lexicon naming predicates` |
| `positional-line-break`, `positional-handed-listed`, `positional-no-roles` | fixture plants of `gov_tag.py` | ungraded: no naming cell declares plants |
| `splitlines-cuts-a-record-at-a-unicode-break` | gotcha class | ungraded: no naming cell declares class names |

`python tools/lexicon/lexicon.py --suggest read_tracked_text --as py.function` printed `OK`.

### Migration

None. No row of the list moves here. An adopter whose list holds copied rows sees notes in place of reds
at its next update, and `shrink` clears them when it likes.

### Files touched (estimate)

- `tools/playbook/gov_tag.py`
- `tools/playbook/positional.py`
- `tools/playbook/README.md`
- `help/tags.md`
- `memory/gotchas/splitlines-cuts-a-record-at-a-unicode-break.md`
- `memory/gotchas/INDEX.md`
- `memory/map/features/playbook.md`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator
- `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md` and
  `memory/map/generated/inventories.json`, re-rendered by the same generator for S8's class and claim
- `memory/builds/dGradedGrowth/README.md`, re-rendered for the status header
- `memory/project/code-purpose-pending.txt`, re-rendered for the nested function the shared fixture writer
  replaces

TOOL-dGradedGrowth-1 also adds a gotcha class. Both units then write `memory/gotchas/INDEX.md`, so the
two are dispatched one after the other.

### Alternatives rejected

- Changing `splitlines()` to a newline split inside `read_positional`. It leaves two parsers of one
  command's output, the lone carriage return and the ignored exit code.
- Catching the `ValueError` and skipping the record. The citation would go ungraded with no word.
- Removing the copied rows from the list at the kit's update. The list is the repository's and only
  `shrink` writes it.
- Dropping the whole `stale` finding for paths under `prompts/`. A citation truly deleted there must
  still red.

## 5. Production-readiness checklist

- **security** — No new write path. The same `git grep` runs with the same fixed arguments.
- **perf / scale** — One `git grep` replaces one, with the same pathspec. The note is a lookup over a
  list already collected.
- **error / empty / loading states** — A failed `git grep` is now a refusal, exit 2. A file that cannot
  be read is left out, as today. No roles kit: the refusal, only where a handoff's marker is present.
- **observability** — The note names the row, the record and the verb that clears it. The stale count
  stays exact.
- **risks** — A repository whose `git grep` failed unnoticed goes from a false pass to a refusal. That
  is the intent.
- **testing** — Three plants, two red on main's code as it stands, one red only with the handler
  removed.
- **migration** — None.
- **user docs** — `help/tags.md` and `tools/playbook/README.md`.

## 6. Acceptance criteria

`P <plant>` is `python tools/playbook/gov_tag.py --fixture --plant <plant>`, which builds its own
scratch repository and removes it.

- **AC1** — When `python tools/playbook/gov_tag.py --fixture --plant positional-line-break` runs, it
  exits 1, prints each of the four section references as `unlisted` once, and holds no `Traceback`.
  Red when: the reader splits with `splitlines`, as on main's code, where the call dies with
  `ValueError`.
- **AC2** — When `python tools/playbook/gov_tag.py --list-positional` runs in this tree before and after
  the change, the two outputs are equal and not empty.
  Red when: the shared reader's pathspec or its carriage-return rule moves a key.
  figure: the row count is DERIVED at observation.
- **AC3** — When AC1's command runs, it prints one `positional — handed:` line for the handoff whose
  head holds one lone carriage return on each of two lines, at the line number `git grep -n` prints for
  the copy.
  Red when: the file is read with translated newlines, so the copy's line is off by two and the copy is
  graded.
- **AC4** — When `python tools/playbook/gov_tag.py --fixture --plant positional-handed-listed` runs, it
  exits 0 and prints `positional — listed copy:` with the handoff's path, the reference and the brief's
  path, `0 stale`, and no `gone from the tree`. After the plant's `shrink` the note is absent and the
  check exits 0.
  Red when: every listed row outside the graded population is stale, as on main's code, which exits 1.
- **AC5** — When `python tools/playbook/gov_tag.py --fixture --plant positional-stale` runs, its row
  `removed: rc=1, stale named` still prints.
  Red when: the note swallows a reference that is truly gone.
- **AC6** — When `python tools/playbook/gov_tag.py --fixture --plant positional-no-roles` runs, it first
  prints that the tree without a handoff exits 0, then exits 2 with a refusal naming `roles_lib.py`.
  Red when: the `except LookupError` is removed and the plant ends in a traceback, or the loader runs
  for a tree with no handoff and the twin refuses.
- **AC7** — When `git grep -n 'listed copy' -- help/tags.md tools/playbook/README.md
  tools/playbook/positional.py` runs, each page and the module's docstring name the note, and say it is
  not red and that `shrink` drops the row.
  Red when: a page still says every row the tree no longer grades is stale.
- **AC8** — When `python tools/memory-tree/gotchas.py --for-paths tools/playbook/gov_tag.py` runs, it
  lists `splitlines-cuts-a-record-at-a-unicode-break`.
  Red when: the class is absent, or names no path that anchors it.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `positional (the citation check alone)` · `tags positional selftest` · `tags (the resolver's checks)` · `policy fixtures` · `govkit selftest` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

The self-test legs run outside any pass.

New arm: tools/playbook/positional.py · covers AC1 AC3 · the `positional-line-break` plant and its rows in SELFTEST_ROWS; red on main's code as it stands · none
New arm: tools/playbook/positional.py · covers AC4 · the `positional-handed-listed` plant and its rows; red on main's code as it stands · none
New arm: tools/playbook/positional.py · covers AC6 · the `positional-no-roles` plant and its rows; green on main's code, red with the `except LookupError` of `load_roles_lib` removed · none

## 8. Open questions

- **F1 — Is a listed row that became a handed copy a note, or a red with a true message?**
  - (a) A note. Nothing in the repository is wrong, and the row costs nothing until somebody runs
    `shrink`.
  - (b) A red that says what happened. The list stays exactly equal to the graded population, and every
    adopter holding a handoff reds once at the kit's update for an edit it did not make.

  Recommendation: (a). It is the review's preference, and the list only ever needs to be no shorter than
  the tree.
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft from `2026-12-20-prompt-TOOL-dGradedGrowth-1-spec-brief`, unit 3.
- rev-2 · 2026-12-20 · §4 · AC3 · folds `2026-12-20-build-TOOL-dGradedGrowth-3-deviation-1` (stricter):
  the line-break plant's handoff holds two lone carriage returns, since the arm stays green over the
  broken read at a shift of one, and the account of the shift says so. Folds
  `2026-12-20-build-TOOL-dGradedGrowth-3-deviation-2` (additive): Files touched gains the five generated
  files the class, the status header and the moved function re-render.

## 10. Reuse audit

This unit extends `tools/playbook/positional.py#read_git_grep`, the NUL-separated reader the file:line
and producer populations already use, and gives it a third caller. The note reuses the `handed` list
that `tools/playbook/positional.py#check_positional` collects, and the arms reuse the
`positional-handed` fixture and `tools/playbook/positional.py#run_selftest`. For the file read that
counts lines as git does, no existing seam fits: every text read in that module goes through
`read_text`, which translates a lone carriage return. No reuse scout has run for this unit; the build's
brief places that record at the close.

Recall terms used: `growth rule role-body budgets.enforce compare base install receipt adopter kit-owned
positional handed spawn idiom`. The query returned TOOL-dFreeFlow-15, which built the handed-copy skip,
and no record that chose the parse in `read_positional`. No open ask over the files touches these
readers.
