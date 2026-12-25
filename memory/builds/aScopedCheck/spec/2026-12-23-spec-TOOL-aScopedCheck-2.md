# TOOL-aScopedCheck-2 — no pin check grades a saved prompt log

**Status:** CLOSED · rev-1 · 2026-12-23 · node a · Tier-2 · base 2199c446 · streams tooling · order 2 · closes TOOL-aCountedHours-24 TOOL-dReboundCard-5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aScopedCheck-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-agent-ledger.md) | log | TOOL-aScopedCheck-1 TOOL-aScopedCheck-3 |
| [2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests.md) | research | TOOL-aScopedCheck-1 TOOL-aScopedCheck-3 |
| [2026-12-23-build-TOOL-aScopedCheck-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aScopedCheck-2-1-acceptance-ledger.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-brief.md) | research | TOOL-aScopedCheck-1 TOOL-aScopedCheck-3 |
| [2026-12-23-prompt-TOOL-aScopedCheck-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-2-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-2-2-builder.md) | log | — |
| [2026-12-23-review-TOOL-aScopedCheck-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-aScopedCheck-1-closing-diff-round1.md) | diff-review | TOOL-aScopedCheck-1 TOOL-aScopedCheck-3 |
| [2026-12-24-review-TOOL-aScopedCheck-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-aScopedCheck-1-closing-diff-round2.md) | diff-review | TOOL-aScopedCheck-1 TOOL-aScopedCheck-3 |

<!-- /gen:spec-records -->

## 1. Goal

A saved prompt log is frozen when it is sent, yet the citation check and the number arm still grade the text it quotes, so
each render can cost a list row and a widen record. The owner ruled that no pin check grades one. This unit passes over the
whole file, and drops the block walk that passed over parts of it.

## 2. Scope (IN)

- **S1** — One function, `positional.read_prompt_logs`, says which files are saved prompt logs. Both modules call it.
  Observed by AC1 and AC2.
- **S2** — In such a file neither the file:line citations, the section citations, the pinned lines, the symbol citations nor
  the numbers are read, in the whole run and in a run over named files. Observed by AC1 and AC2.
- **S3** — Every other file of a `prompts/` folder stays graded: a brief, a fold, and a file that only quotes a marker
  inside a fence. Observed by AC1 and AC2.
- **S4** — A list row for a saved log is a note and never red, and `shrink` takes it off either list. Observed by AC3.
- **S5** — `positional.derive_handed_lines` and `positional.read_handed_lines` go, with every print and parameter that
  exists only for handed copies. The summary line counts the logs passed over instead. Observed by AC4 and AC5.
  **Readers:** by name: `tools/playbook/positional.py`, `tools/playbook/gov_tag.py`
  by value: `tools/playbook/gov_tag.py`, whose `--json` summary carries the counts, `tools/playbook/README.md` and
  `help/tags.md`, which describe the printed lines. A search of `tools`, `skills`, `help` and `.githooks` for `handed copies`
  and for the `handed` count finds no other.
- **S6** — Both lists are shrunk in the pass. Observed by AC6.

## 3. Non-goals (OUT)

- Loosening a rule for a brief, a spec or a record.
- The arms that are no pin check. `one-subject` still prints a saved log's twice-used heading as frozen.
- A faster whole run.
- `tools/roles/handoff.py`, which renders the logs and does not change.

### Edges

- **consumes-from** `TOOL-aScopedCheck-1` — the readers' `files` parameter, through which a run over named files asks for the
  logs among them alone.
- **hands-off** `TOOL-aScopedCheck-3` — the number arm its command runs, which passes over a log.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| `positional.read_handed_lines` finds the logs by path shape and marker, and keeps only the lines inside handed blocks | `tools/playbook/positional.py` |
| The file:line and the section reader each call it and drop those lines; the pin and the symbol reader do not | `tools/playbook/positional.py#check_positional` |
| A marker quoted inside a fence is not the file's own | `tools/roles/roles_lib.py#extract_unfenced_marker` |
| The roles kit is loaded on demand, and its absence is a refusal | `tools/playbook/tag_index.py#load_roles_lib` |
| The number arm reads every record and never asks for a marker | `tools/playbook/writing_practice.py#read_fact_rows` |

### The predicate

```text
read_prompt_logs(root, memory_root, files=None) -> set of paths
```

A path is in the set when it matches `<memory root>/builds/<slug>/prompts/<name>.md`, one level deep, and
`extract_unfenced_marker` reads a marker in its text. The candidates come from `read_git_grep` for a line opening
`<!-- gov:handoff ` under `<memory root>/builds/`, or in the named files with `--untracked`. So a tree with no such line never
loads the roles kit, as today.

A prototype over the tree found 3008 logs in 2.8 s (PINNED 2026-12-23), the count of the concept test.

### The citation check

- Each verb that reads the tree asks for the set once and hands it to its readers as `logs`, in the place of `handed`.
  `check_pins` and `read_symbol_citations` take it too. A reader drops every hit whose path is in the set.
- `read_positional` in `gov_tag.py` asks for the set itself where it is given none, for `--list-positional`.
- In `check_positional`, a listed row the tree does not hold is stale, unless its path is in the set. Then it prints
  `positional — listed log: <path> <ref> is in a saved prompt log, which no pin check grades; positional.py shrink drops the row`
- The lines `positional — handed:` and `positional — listed copy:` go. The summary says `<n> saved prompt logs passed over`
  where it said `<n> handed copies`, and the count's key is `logs`. The figure is the size of the set.
- `load_roles_lib` says that the pin checks read a saved prompt log's marker through the roles kit.

The ledger legs do not grade these rows a second time. `ratchet (both ways)` prints a population that names another leg and
runs no seed for it, and both lists name another leg (`tools/memory-tree/ratchet.py#run_both_ways`). So a sibling branch that
widened a row for a log merges green, and the next `shrink` drops it.

### The number arm

`read_fact_rows` drops each row whose path is in the set, which it asks for through `positional.read_prompt_logs`, and answers
the set beside the rows. Its two callers are `check_pinned_facts` and the `--list` form of `run_check`. A listed row for a log
prints `pinned-facts: listed log · ...` with the same reason, and `--shrink` drops it. The count line gains the logs passed
over. A `ti.TagError` from the roles kit is a `Refused`, exit 2.

### The plants

| Plant today | Becomes |
|---|---|
| `positional-handed` | `positional-log`: the brief, a fold and a file quoting a marker inside a fence are graded; the log beside them carries one fault of each of the four citation kinds and none is printed |
| `positional-handed-listed` | `positional-log-listed`: a listed row for the log is a note, and `shrink` drops it |
| `positional-line-break` | the same without its log, whose line numbers no longer decide anything |
| `positional-no-roles` | the same, with the new words of the refusal |
| none | `log-fact`, of `writing_practice.py`: a figure in a log is not red, and the same figure in the brief is |

`derive_handed_block` goes, and `derive_handoff_files` shrinks to the files of the first row. The rows of SELFTEST_ROWS that
pinned the old lines are rewritten.

### What the predicate cannot see

It reads a place and a marker, not who wrote the file. A record written by hand, saved under `prompts/` with a marker line
pasted at its head, is passed over. Nor does it check the marker's hashes, which the spawn guard does.

### Inventory

| Name | Cell |
|---|---|
| `read_prompt_logs` | `py.function` |
| `positional-log`, `positional-log-listed`, `log-fact`, plants | none |

### Migration

No stored shape changes. Both lists lose rows: 355 of the citation list and 754 of the number list stand for saved logs
(PINNED 2026-12-23). `positional.py shrink` and `writing_practice.py check pinned-facts --shrink` write them. An adopter's
rows turn into notes at its next update, and its own `shrink` drops them.

### Files touched (estimate)

- `tools/playbook/positional.py`
- `tools/playbook/gov_tag.py`
- `tools/playbook/writing_practice.py`
- `tools/playbook/tag_index.py`
- `tools/playbook/README.md`
- `help/tags.md`
- `memory/project/positional-refs.txt`
- `memory/project/unpinned-facts.txt`
- `memory/map/generated/symbols.json`

The pass commit also carries the unit's own records and the indexes the pre-commit hook asks for.

### Alternatives rejected

- **Filter inside `read_git_grep`.** It is one place, but the symbol reader and the number arm do not pass through it, and
  the note and the count need the set anyway.
- **Pass over the whole `prompts/` folder.** Briefs live there, and the ruling keeps them graded.
- **Keep a line for each citation passed over.** Nobody can act on one, and the count says that a class was left out.

## 5. Production-readiness checklist

- security — The class is a place and a marker, and its limit is stated above. No write path is added.
- perf / scale — One read of the set for each verb, instead of two walks over the handed blocks.
- error / empty / loading states — No roles kit beside a log is a refusal, as today. No log is an empty set.
- observability — The summary line of each check counts the logs passed over.
- risks — A brief read as a log would go ungraded. AC1 holds a brief and a quoted marker to red.
- testing — The plants above, and a probe of the set over the real tree.
- migration — The rows drop by the two `shrink` verbs.
- user docs — `help/tags.md` and `tools/playbook/README.md`, their passages on the handed copy.

## 6. Acceptance criteria

- **AC1** — When `python tools/playbook/gov_tag.py --fixture --plant positional-log` runs, it exits 1. It prints `unlisted` for
  the brief, the fold and the file that quotes a marker in a fence, no line naming the log, and
  `1 saved prompt logs passed over`.
  Red when: a reader of any of the four kinds still reads the log, or a file with no marker of its own is passed over.
- **AC2** — When `python tools/playbook/writing_practice.py --fixture --plant log-fact` runs, it is red for the figure in the
  brief, in a spec and in a record, and prints nothing for the same figure in the log.
  Red when: `read_fact_rows` does not ask for the set.
- **AC3** — When `python tools/playbook/gov_tag.py --fixture --plant positional-log-listed` runs, the check exits 0 with the
  `listed log` note, and after `shrink` it exits 0 without it.
  Red when: a row for a log is stale, or `shrink` keeps it.
- **AC4** — When `git grep -nE "derive_handed|read_handed_lines|handed copies|listed copy" -- tools/playbook help` runs, it
  prints nothing.
  Red when: code, a plant or a page still states the block walk.
- **AC5** — When `git diff --numstat <commit of unit 1> -- tools/playbook/positional.py tools/playbook/gov_tag.py` runs over the
  built tree, the two files together lose more lines than they gain.
  Red when: the block walk was kept beside the set.
- **AC6** — When a `python -c` probe reads both lists through `positional.read_list` and asks `positional.read_prompt_logs`
  for the set, no row of either names a path in it, and the set is not empty.
  Red when: a list was not shrunk, or the set is empty and the probe judged nothing.
  figure: DERIVED at observation.
- **AC7** — When `python tools/playbook/gov_tag.py --fixture --plant positional-no-roles` runs, it exits 2 with the refusal that
  names `roles_lib.py`, and the tree without a log is graded without it.
  Red when: a missing roles kit reads as a tree with no log.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`positional (the citation check alone)` · `tags (the resolver's checks)` · `writing practice (records and units)` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `policy fixtures` · `govkit selftest` · `tags positional selftest`

New arm: tools/playbook/positional.py · covers AC1 AC3 AC7 · the `positional-log`, `positional-log-listed` and `positional-no-roles` rows of SELFTEST_ROWS, moved from the handed copy; staged by a set that is always empty · none

The plant of AC2 is run by no leg, as every plant of `writing_practice.py` is today. It is a probe.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aScopedCheck-1-brief`.

## 10. Reuse audit

The seam is `positional.read_handed_lines`, which already holds the class: its path shape, its marker read and its load of the
roles kit on demand. The unit keeps those three and drops the walk. The marker reader is `extract_unfenced_marker` in
`tools/roles/roles_lib.py`, used as it is, and no existing seam fits the number side, which never asked for a marker. The
evidence is test 2 of `2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests`.

`gotchas.py --for-paths` over the touched files selects `two-answers-to-one-question`, answered by the one predicate both
modules call, and `fixture-passes-by-finding-nothing`, answered by the graded brief beside the log in each plant.

Recall terms used: positional pinned-facts citation handed prompt-log handoff marker grandfathered per-file spec-tokens hygiene pass-legs frozen
