# TOOL-aScopedCheck-3 — one command runs a spec writer's four checks

**Status:** CLOSED · rev-1 · 2026-12-23 · node a · Tier-2 · base 2199c446 · streams tooling · order 3 · closes TOOL-aCountedHours-21

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aScopedCheck-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-agent-ledger.md) | log | TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 |
| [2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests.md](../build/2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests.md) | research | TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 |
| [2026-12-23-build-TOOL-aScopedCheck-3-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aScopedCheck-3-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aScopedCheck-3-widen-1.md](../build/2026-12-23-build-TOOL-aScopedCheck-3-widen-1.md) | widen | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-1-brief.md) | research | TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 |
| [2026-12-23-prompt-TOOL-aScopedCheck-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aScopedCheck-3-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aScopedCheck-3-2-builder.md) | log | — |
| [2026-12-23-review-TOOL-aScopedCheck-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-aScopedCheck-1-closing-diff-round1.md) | diff-review | TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 |
| [2026-12-24-review-TOOL-aScopedCheck-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-aScopedCheck-1-closing-diff-round2.md) | diff-review | TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 |

<!-- /gen:spec-records -->

## 1. Goal

A spec writer runs four checks by hand, one after another, and one of them once for each spec. This unit adds one flag to
`check-spec-tokens.py` that runs the four side by side over a list of specs and answers for all of them. It also makes
`--help` print usage, where today it runs the whole check. That answers the `--help` part of TOOL-aCountedHours-20, an ask that
stays open.

## 2. Scope (IN)

- **S1** — `check-spec-tokens.py --run-checks <spec>...` runs hygiene check 12, the spec tokens, the lexicon and the number arm
  over the specs, as child processes side by side. Observed by AC1 and AC2.
- **S2** — It prints each child's output under its name, then one verdict line for each, and exits with the highest exit
  status among them. Observed by AC1 and AC2.
- **S3** — A checker the repository does not have is named as not run. An operand that is no spec refuses with exit 2 before
  any child starts. Observed by AC3 and AC4.
- **S4** — `--help` and `-h` print the usage and exit 0, grading nothing. The usage is read from the docstring's own command
  lines. Observed by AC5.
- **S5** — The spec writer's role text names this command in place of the four, and is no longer than before.
  Observed by AC6.

## 3. Non-goals (OUT)

- A new file, and any rule of a checker written a second time.
- The rest of TOOL-aCountedHours-20, a refusal of an unknown flag included.
- The citation check of unit 1. The spec writer's checks are four.
- `--check-specs` of the unattended driver, which asks other questions of a spec.

### Edges

- **consumes-from** `TOOL-aScopedCheck-1` — the number arm over named files, which reads a spec git does not track.
- **consumes-from** `TOOL-aScopedCheck-2` — the number arm as that unit leaves it, the last change to its output.

## 4. Design

### Current code

| Fact | Where |
|---|---|
| `main` looks for each flag it knows and ignores any other word, so `--help` grades the tree | `tools/check-spec-tokens.py#main` |
| `--spec` already turns operands into sorted specs, or prints a refusal | `tools/check-spec-tokens.py#read_named_specs` |
| A sibling kit is found by its anchor file, or not at all | `tools/check-spec-tokens.py#resolve_kit_dir` |
| Modules of the memory-tree kit are loaded by path | `tools/check-spec-tokens.py#load_kit_module` |
| The packet join already runs children side by side, at most four at once | `tools/check-spec-tokens.py#scan_live_packets` |
| Hygiene takes exactly one `--spec` for each call | `tools/memory-tree/check-memory-hygiene.sh` |

### The command

`main` answers `--run-checks` when it is the first word, once it knows the root, and hands the rest to
`run_spec_checks(root, args)`. The operands go through `read_named_specs`.

| Name | Child, run from the root |
|---|---|
| `memory hygiene · <spec>`, one for each spec | `<bash> check-memory-hygiene.sh --only 12 --spec <spec>` |
| `spec tokens` | this file, `--spec <spec>...` |
| `lexicon` | `lexicon.py`, whole, as its leg runs it |
| `writing practice` | `writing_practice.py check pinned-facts <spec>...` |

- Each script is found by `resolve_kit_dir` with its kit and its file name. A `LookupError` makes the row `not run`.
- The shell is `scan_bash` of the memory-tree kit's `tree_lib`, loaded by `load_kit_module` and asked for a bash that sees the
  hygiene script. It runs each candidate, so WSL's launcher is never taken for Git's bash. Where none runs, the row's status is
  2 with the resolver's refusal as its output. That kit is the one that holds the script, so no block is copied in here.
- The Python children run under `sys.executable`.
- Every child gets `PYTHONIOENCODING=utf-8`, since a piped Python on Windows writes the ANSI code page. Its standard error is
  joined to its output in the order written.
- A thread pool of four runs them. More specs mean more hygiene children, and still four at once.

### The output

```text
== memory hygiene · <spec>
<the child's output>
== spec tokens
<the child's output>
...
spec-tokens: run-checks · memory hygiene · <spec> · exit 0
spec-tokens: run-checks · spec tokens · exit 1
spec-tokens: run-checks · lexicon · not run · <the lookup's reason>
spec-tokens: run-checks · writing practice · exit 0
```

The rows keep the table's order, whatever ends first. A row that did not run moves no exit status, and its line is what keeps
it from reading as a pass.

### The usage

`print_usage` prints the docstring lines that open with exactly two spaces and hold `<prefix>/check-spec-tokens.py`, under one
`usage:` line. At the base those are the nine command lines (PINNED 2026-12-23) and nothing else. `--pass-spec` has a paragraph
and no command line, so it gains one, and so do `--run-checks` and `--help`. `main` answers `--help` or `-h`, wherever it
stands, before it asks git for the root.

### The role text

One bullet of `tools/roles/agents/gov-spec-writer.agent.md` changes, the one that opens "Your four gates". It gets shorter:

```text
- Your four gates, every finding fixed before you return: `check-spec-tokens.py --run-checks
  <path>...` runs all four over your specs. Where this repository lacks it, run the lexicon,
  `check-memory-hygiene.sh --only 12 --spec <path>` and `writing_practice.py check pinned-facts
  <path>...`, which reds an unpinned figure.
```

The fallback stays because the checker does not ship to an adopter, while the role does. The role hook admits the command: its
words are no leg's, and the lexicon and the writing practice are in the role's own `gates`. The repository's paragraph on how a
`--spec` run reads, in `.governance/instructions.toml`, stays true, since the child prints those lines.

In `help/roles.md`, the paragraph on the spec writer's gates says that the writer runs one command, and that its number arm reads
a spec not yet committed.

### Inventory

| Name | Cell |
|---|---|
| `run_spec_checks`, `print_usage` | `py.function` |
| `--run-checks` | none; `run` is the lexicon's verb for a process run to completion with its outcome reported |

### Files touched (estimate)

- `tools/check-spec-tokens.py`
- `tools/check-spec-tokens.test.sh`
- `tools/roles/agents/gov-spec-writer.agent.md`
- `.claude/agents/gov-spec-writer.md`
- `.claude/roles.json`
- `help/roles.md`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

The pass commit also carries the unit's own records and the indexes the pre-commit hook asks for. A suite that grows past its
row in `memory/project/shell-role.txt` needs a widen record.

### Alternatives rejected

- **`--checks` or `--check-all`.** Each reads like the driver's `--check-specs`, which is another question.
- **Import the checkers and call them.** Three are programs with their own state and exits, and one is a shell script.
- **One hygiene call for all specs.** Its `--build` form grades a whole build, which is not the list.

## 5. Production-readiness checklist

- security — The operands are resolved to specs inside the root before any child starts. No shell parses them.
- perf / scale — The wait is the slowest child, and at most four run at once.
- error / empty / loading states — No operand and a wrong one refuse. A missing kit is named. A missing bash is status 2.
- observability — One verdict line for each child, with its exit status.
- risks — A row that did not run read as a pass. Its own words answer that.
- testing — Probes in a scratch clone, and three arms of the suite.
- migration — N/A: no stored shape changes.
- user docs — `help/roles.md`, and the usage itself.

## 6. Acceptance criteria

The clone is a scratch clone under `%TEMP%` with a short path, holding the built files. "Apart" is each child's command run by
hand there with the same `PYTHONIOENCODING`.

- **AC1** — When `python tools/check-spec-tokens.py --run-checks <a> <b>` runs in the clone over two clean specs, it exits 0.
  Each part holds the output its command gives apart, and five verdict lines say `exit 0`.
  Red when: a child runs with other words than the command it stands for, or one spec gets no hygiene row.
  cost: the slowest child, about a minute and a half on a busy node a.
- **AC2** — When the same command, `--run-checks`, runs over a pair where one spec has an empty section, a leg name that does not
  resolve and an unpinned figure, each of those three rows has the status its command has apart, and the finding. The lexicon
  reads no spec and says `exit 0`. The command exits with the highest of them.
  Red when: a child's status is lost, or the last child's status stands for all.
- **AC3** — When `tools/lexicon` is renamed in the clone and the command runs, `lexicon` is `not run` with the places looked in,
  and the exit status is the one the other rows give.
  Red when: a missing checker is silent, reads as `exit 0`, or stops the others.
- **AC4** — When `check-spec-tokens.py --run-checks tools/check-spec-tokens.py` runs, and with no operand, it exits 2 with the
  `REFUSING` line of `read_named_specs` and no `==` line.
  Red when: a child starts before the operands are judged.
- **AC5** — When `check-spec-tokens.py --help` and `-h` run in a folder outside any repository, each exits 0 and prints the usage,
  with no `live spec(s)` line. Every flag that `grep -oE '"--[a-z-]+" in argv' tools/check-spec-tokens.py` finds, and
  `--run-checks`, is in it.
  Red when: the help is answered after the root is asked for, or a flag has no command line.
- **AC6** — When `grep -c -- "--run-checks" .claude/agents/gov-spec-writer.md` runs it prints 1, and `wc -c` gives the source
  `tools/roles/agents/gov-spec-writer.agent.md` no more bytes than it has at `2199c446`.
  Red when: the agent files were not rendered again, or the role grew.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`spec tokens (a spec's own names resolve)` · `roles catalogue` · `writing practice (records and units)` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `check-wiring self-test` · `spawn-guard self-test` · `policy fixtures` · `spec-tokens self-test`

New arm: tools/check-spec-tokens.test.sh · covers AC5 · `--help` exits 0 with the usage and no `live spec(s)` line; staged by the checker at `2199c446`, which grades the tree · FLOOR_ASSERTIONS up by the arm's assertions
New arm: tools/check-spec-tokens.test.sh · covers AC4 · `--run-checks` over a file that is no spec refuses with exit 2; staged by a call that starts the children first · FLOOR_ASSERTIONS up by the arm's assertions
New arm: tools/check-spec-tokens.test.sh · covers AC2 · a spec with a leg name that does not resolve gives the `spec tokens · exit 1` verdict line; staged by a runner that drops the child's status · FLOOR_ASSERTIONS up by the arm's assertions

## 8. Open questions

- **F1 — which form of the writing practice does the command run?** (a) The number arm over the named specs. (b) The whole leg,
  as the role text names it today.
  RESOLVED (agent, 2026-12-23, delegated): (a). The whole leg reads tracked files, so it passes a spec the writer has just
  created. Its other arms can red nothing in a spec: `one-subject` and `one-door` print a finding under `builds/` as frozen, and
  `rationale-apart` reads units and the document registry.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aScopedCheck-1-brief`.

## 10. Reuse audit

The seams are all in `tools/check-spec-tokens.py`: `read_named_specs` for the operands, `resolve_kit_dir` for each checker,
`load_kit_module` for the shell finder, and the pool of `scan_live_packets` as the pattern. The brief named `scan_bash` in
`tools/gate-lint/legacy_ledger.py`; the copy in `tools/memory-tree/tree_lib.py` is used, since this file already loads that kit
and `corpus_ids.py` imports it the same way. No existing seam fits a runner of several checkers over a list of specs: the bar
and the pass legs run each as a leg of its own. The evidence is test 3 of `2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests`.

`gotchas.py --for-paths` over the touched files selects `criterion-asserts-what-its-own-command-cannot-show`, answered by
running each command apart in AC1 and AC2, and `two-answers-to-one-question`, answered by the usage read from the docstring.

Recall terms used: positional pinned-facts citation handed prompt-log handoff marker grandfathered per-file spec-tokens hygiene pass-legs frozen
