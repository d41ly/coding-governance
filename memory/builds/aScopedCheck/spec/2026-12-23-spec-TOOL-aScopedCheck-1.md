# TOOL-aScopedCheck-1 — the citation check and the number arm read the files they are handed

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446 · streams tooling · order 1 · closes TOOL-aCountedHours-9

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aScopedCheck-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aScopedCheck-1-2-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-2-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aScopedCheck-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-agent-ledger.md) | log | TOOL-aScopedCheck-2 TOOL-aScopedCheck-3 |
| [2026-12-23-build-TOOL-aScopedCheck-1-deviation-1.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-aScopedCheck-1-deviation-2.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-aScopedCheck-1-deviation-3.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-aScopedCheck-1-red-fix-1.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-red-fix-1.md) | red-fix | — |
| [2026-12-23-build-TOOL-aScopedCheck-1-red-fix-2.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-red-fix-2.md) | red-fix | — |
| [2026-12-23-build-TOOL-aScopedCheck-1-red-fix-3.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-red-fix-3.md) | red-fix | — |
| [2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests.md) | research | TOOL-aScopedCheck-2 TOOL-aScopedCheck-3 |
| [2026-12-23-build-TOOL-aScopedCheck-1-widen-2.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-widen-2.md) | widen | — |
| [2026-12-23-build-TOOL-aScopedCheck-1-widen-3.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-widen-3.md) | widen | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-6-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-7-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-7-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-8-builder.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-8-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-brief.md) | research | TOOL-aScopedCheck-2 TOOL-aScopedCheck-3 |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-fix-brief.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-fix-brief.md) | research | — |
| [2026-12-23-review-TOOL-aScopedCheck-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-aScopedCheck-1-closing-diff-round1.md) | diff-review | TOOL-aScopedCheck-2 TOOL-aScopedCheck-3 |
| [2026-12-24-review-TOOL-aScopedCheck-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-aScopedCheck-1-closing-diff-round2.md) | diff-review | TOOL-aScopedCheck-2 TOOL-aScopedCheck-3 |

<!-- /gen:spec-records -->

## 1. Goal

`positional.py check <file>` accepts a file name and ignores it, so a builder must run the whole tree or commit first and
learn of a bad citation from the pass legs. This unit makes the citation check and the number arm honour the files they
are given, untracked ones too, and has the builder run both before it commits.

## 2. Scope (IN)

- **S1** — `positional.py check <file>...` reads those files alone and prints for them what the whole run prints for them,
  a list row that a named file no longer holds included. Observed by AC1.
- **S2** — A file git does not track yet is read, and each of its lines counts as not yet committed. Observed by AC2.
- **S3** — A name that is no file in the repository is refused with exit 2, and so is a directory. Observed by AC3.
- **S4** — `writing_practice.py check pinned-facts <file>...` takes files the same way, through the same resolver.
  Observed by AC4 and AC5.
- **S5** — With no file, both checks print and exit as they do today. Observed by AC6.
- **S6** — The builder's role text has it run both over the files it is about to commit and fix what they find, and is no
  longer than before. Observed by AC7.
- **S7** — One sentence in the docstring of `positional.py`, and one in `help/tags.md`, say what a run over named files
  cannot see. Observed by AC8.

## 3. Non-goals (OUT)

- A new flag. The names trail the verb that exists.
- A faster whole run, and any new thing to grade.
- `seed`, `shrink` and `list` over named files. Each reads the whole tree.
- The other arms of the writing practice over named files.
- `tools/run-gates/pass_shell.py`, and which legs the pass legs hold.

### Edges

- **hands-off** `TOOL-aScopedCheck-2` — it passes over saved prompt logs in both forms of both checks.
- **hands-off** `TOOL-aScopedCheck-3` — its one command runs the number arm over the specs it is given.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| `main` parses one optional file and hands it to `pin` alone, so `check` drops it | `tools/playbook/positional.py#main` |
| The one reader of `git grep` already takes the paths it reads, and extra flags | `tools/playbook/positional.py#read_git_grep` |
| The section reader asks that reader for `*.md` | `tools/playbook/gov_tag.py#read_positional` |
| Symbol citations are read over `git ls-files` for `*.md` | `tools/playbook/positional.py#read_symbol_citations` |
| A blame that fails is a refusal, and a line blame does not name reads as the all-zero commit | `tools/playbook/positional.py#read_grandfathered` |
| Records are read over `git ls-files` for the Markdown under the memory root | `tools/playbook/writing_practice.py#read_records` |
| An empty records population is a refusal | `tools/playbook/writing_practice.py#derive_counts` |

### One resolver

`resolve_named_files(root, names)` in `positional.py` turns the names into a sorted tuple of repository paths. It resolves
each name as `run_pin` does, by `os.path.realpath` against the working directory. A name passes when it is a file under the
root and `git ls-files --cached --others --exclude-standard` lists it. Any other name raises `ti.TagError` naming it, before
anything is graded, and `main` already prints that as `tags: refused · ...` with exit 2. So a missing file, a directory, a
file outside the root and an ignored file are each refused, and none reads as clean.

Each path reaches git as a `:(literal)` pathspec, so a bracket or a star in a name is no pattern.

### The citation check

`run_check` and `check_positional` gain a last parameter `files`, None for the whole tree. `check_positional` hands it to
its readers, each of which takes it as an optional last parameter too.

| Reader | With `files` |
|---|---|
| `read_file_line_rows`, `check_pins` | `read_git_grep` over the named files, with `--untracked` and `--no-exclude-standard` |
| `read_section_rows` and `read_positional` | the same, over the named files ending `.md` |
| `read_symbol_citations` | the named files ending `.md`, in place of `git ls-files` |
| `check_symbols` | a cited file that is named in the same call counts as tracked, since one commit brings both |
| `check_producers` | the query as today with the same two flags, then its hits and the kept rows of the named files |
| `check_positional` | the list's rows whose path is named, so a stale row of another file is not mentioned |

- `--untracked` alone walks the folder under the ignore rules and passes over a tracked file they match, so naming such a
  file would read as clean. `--no-exclude-standard` lifts those rules, and the resolver has already refused an ignored
  file git does not track.
- `read_git_grep` answers no hit where it is given no path. Its call always carries one exclusion, and git reads an
  exclusion alone as the whole tree. A call naming only a `.py` file would reach that through the section reader.
- `read_line_commits` runs blame first, and answers `{}` where it fails for a path `git ls-files` does not list. Asking the
  listing first would start one more git process for each record the whole run blames. Its caller already reads a missing
  line as the all-zero commit, which is graded. A failed blame of a tracked file stays a refusal. The check never touches
  the index.
- The `unarmed` line asks the whole list, not the narrowed one, or every clean file would print it.
- The run opens with `tags: positional · <n> named file(s) read, and no other`, so its green is not taken for the tree's.
- `main` takes `file` as a list. `pin` still wants exactly one. `seed`, `shrink`, `list` and `producers` given a file are a
  usage error, since dropping a name in silence is the fault this unit closes.

`gov_tag.py check` calls `check_positional` without `files`, so the `tags` leg does not change.

### The number arm

- `main` takes trailing files after the arm, and `run_check` resolves them through `positional.resolve_named_files`. Files
  beside another arm, or beside `--seed`, `--shrink` or `--list`, exit 2 with one line. A `ti.TagError` prints and exits 2.
- `read_populations` hands the files to `read_records`, which then takes the named `.md` files under the memory root in place
  of `git ls-files`. Units and documents are read as today, which took half a second (PINNED 2026-12-23).
- `read_fact_rows` keeps the unit rows whose path is named, and `check_pinned_facts` the list rows whose path is named.
- `derive_counts` does not refuse an empty population when files were named. A builder hands both checks every file of its
  commit, and most are no record. It prints one more line,
  `pinned-facts: <n> named file(s) read, <m> of them no record and no unit source`, so a file nothing graded is counted.

### What a run over named files cannot see

A citation in another file that this file's change breaks: a symbol renamed here and cited there. The whole run at the pass
legs sees it. The docstring and the help page say so.

### The role text

One bullet of `tools/roles/agents/gov-builder.agent.md` changes, the one that opens "Verify with a fixture". The role sits
two bytes under its budget (PINNED 2026-12-23), so the bullet pays for its own sentence and may not grow:

```text
- Verify with a fixture or a probe of your change: `python -c`, `node -e`, or your unit's CLI.
  Before you commit, run `positional.py check <file>...` and `writing_practice.py check pinned-facts
  <file>...` over its files and fix what they find. The lexicon is the one gate you run; a hook
  refuses the rest. Return by name each criterion only a gate or suite can observe, and each new
  arm the close owes RED.
```

What pays: the words "of the code you changed", "over a scratch fixture", and the clause saying that the main loop runs the
arms at the close. The role hook compares a command with a gate leg word for word, so neither command with a file after it is
a leg, and the hook lets a builder run both (`tools/hooks/scratch-guard.js#checkGateLeg`). The agent files are rendered again
by `python tools/roles/render_agents.py`.

### Inventory

| Name | Cell |
|---|---|
| `resolve_named_files` | `py.function` |
| `derive_named_rows` | `py.function` |
| `positional-files`, a plant of `gov_tag.py` | none |
| `named-files`, a plant of `writing_practice.py` | none |

Both functions stand in `positional.py`. `derive_named_rows` keeps the rows of a keyed list whose path is named, and the
reference list, the producer list and the facts list are each narrowed through it.

### Files touched (estimate)

- `tools/playbook/positional.py`
- `tools/playbook/gov_tag.py`
- `tools/playbook/writing_practice.py`
- `tools/roles/agents/gov-builder.agent.md`
- `.claude/agents/gov-builder.md`
- `.claude/roles.json`
- `help/tags.md`
- `memory/map/generated/symbols.json`

The pass commit also carries the unit's own records and the indexes the pre-commit hook asks for.

### Alternatives rejected

- **Run the whole check and filter its lines.** It gives the same words, and costs the whole run the builder is avoiding.
- **An intent-to-add entry for an untracked file.** Blame would then answer by itself, but a check must not write the index.

## 5. Production-readiness checklist

- security — Names reach git after `--` as literal pathspecs. No write path is added.
- perf / scale — One small file took 1.2 to 2.4 s in the concept test (PINNED 2026-12-23). The number arm keeps its unit read.
- error / empty / loading states — A name that is no file is refused. A file that is no record is counted, not refused.
- observability — Each run over named files says how many it read.
- risks — A green over named files read as the tree's green. The opening line and the docstring answer it.
- testing — One plant for each check, and probes in a scratch clone.
- migration — N/A: no stored shape changes.
- user docs — `help/tags.md`, in the entry for the positional check.

## 6. Acceptance criteria

The clone is a scratch clone under `%TEMP%` with a short path, holding the built files.

- **AC1** — When `python tools/playbook/gov_tag.py --fixture --plant positional-files` runs, it plants an unlisted file:line
  citation, a section citation, a bad pin, a dead symbol and a stale list row in one committed file, and another such
  citation in a second. It prints that the run over the first file gave exactly the red lines the whole run gave for it, and
  none naming the second.
  Red when: a reader still reads the whole tree, or a stale row of the named file is dropped.
- **AC2** — When the same plant, `positional-files`, names an untracked record under `memory/builds/` holding one file:line
  citation, the run exits 1 with that citation `unlisted`. The line is neither grandfathered nor a blame refusal.
  Red when: the untracked file is not read, or the failed `git blame` of it is a refusal.
- **AC3** — When `python tools/playbook/positional.py check no-such.md` runs it exits 2 and prints `tags: refused` with the
  name. With `tools/playbook` in its place, and with an ignored file, it does the same.
  Red when: a name nothing reads exits 0.
- **AC4** — When `python tools/playbook/writing_practice.py --fixture --plant named-files` runs, it plants an unpinned figure
  in one record, another in a second, and a third in an untracked one. The run over the first prints the red line the whole
  arm prints for it and no line naming the second, and the run over the untracked record is red.
  Red when: `read_records` still asks `git ls-files`, or the list's rows for other files read as stale.
- **AC5** — When `writing_practice.py check pinned-facts tools/playbook/positional.py` runs it exits 0 and counts one named
  file as no record. With `one-door` for the arm, with `--shrink` beside the file, and with a missing file, it exits 2.
  Red when: a code file is refused as an empty population, or a file is dropped in silence.
- **AC6** — When `positional.py check` and `writing_practice.py check pinned-facts` run with no file in the clone, once with
  the scripts of `2199c446` and once with the built ones, the two outputs are equal and so are the exit codes.
  Red when: a default changed for the whole run.
  cost: about two minutes for each run of the citation check on node a.
- **AC7** — When `grep -c "check pinned-facts" .claude/agents/gov-builder.md` runs it prints 1, and `wc -c` gives the source
  `tools/roles/agents/gov-builder.agent.md` no more bytes than it has at `2199c446`.
  Red when: the agent files were not rendered again, or the sentence was not paid for.
- **AC8** — When `grep -n "named file" tools/playbook/positional.py help/tags.md` runs, it prints in each file the sentence
  that a citation elsewhere, broken by this file's change, is not seen.
  Red when: either page states the form and not its limit.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`positional (the citation check alone)` · `tags (the resolver's checks)` · `writing practice (records and units)` · `roles catalogue` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `check-wiring self-test` · `spawn-guard self-test` · `policy fixtures` · `tags positional selftest`

New arm: tools/playbook/positional.py · covers AC1 AC2 · the `positional-files` rows of SELFTEST_ROWS; staged by a `check_positional` that ignores `files` · none

The plant of AC4 is run by no leg, as every plant of `writing_practice.py` is today. It is a probe.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aScopedCheck-1-brief`.
- rev-2 · 2026-12-23 · §4 The citation check · §4 Inventory · §6 AC2 · folds
  `2026-12-23-build-TOOL-aScopedCheck-1-deviation-1`, `2026-12-23-build-TOOL-aScopedCheck-1-deviation-2` and
  `2026-12-23-build-TOOL-aScopedCheck-1-deviation-3`: the grep over named files also carries `--no-exclude-standard`, the
  inventory names `derive_named_rows`, and blame runs before the listing is asked, which the Red when of AC2 now says too.
  No status, criterion label or criterion number moves.

## 10. Reuse audit

The seam is `read_git_grep` in `tools/playbook/positional.py`, which already takes paths and flags. The resolver follows
`run_pin`'s rule for a file inside the root, and no existing seam fits its second half, whether git lists the file: a search
for `exclude-standard` over `tools/playbook` finds nothing. The evidence for the narrowed read and for `--untracked` is test
1 of `2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests`.

`gotchas.py --for-paths` over the touched files selects `splitlines-cuts-a-record-at-a-unicode-break`, answered by reading
through the readers that exist, `vacuous-any-over-an-empty-input`, answered by the no-path rule of `read_git_grep`, and
`fixture-passes-by-finding-nothing`, answered by the whole run each plant compares with.

Recall terms used: positional pinned-facts citation handed prompt-log handoff marker grandfathered per-file spec-tokens hygiene pass-legs frozen
