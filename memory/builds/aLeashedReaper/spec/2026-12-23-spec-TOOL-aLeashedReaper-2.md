# TOOL-aLeashedReaper-2 — the quick check counts fork sites over the bar's own files

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446 · streams tooling · order 2 · closes TOOL-aCountedHours-40

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aLeashedReaper-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aLeashedReaper-1-agent-ledger.md) | log | TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-3 |
| [2026-12-23-build-TOOL-aLeashedReaper-1-research-concept-tests.md](../build/2026-12-23-build-TOOL-aLeashedReaper-1-research-concept-tests.md) | research | TOOL-aLeashedReaper-1 |
| [2026-12-23-build-TOOL-aLeashedReaper-2-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aLeashedReaper-2-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aLeashedReaper-2-deviation-3.md](../build/2026-12-23-build-TOOL-aLeashedReaper-2-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-aLeashedReaper-2-widen-2.md](../build/2026-12-23-build-TOOL-aLeashedReaper-2-widen-2.md) | widen | — |
| [2026-12-23-prompt-TOOL-aLeashedReaper-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-brief.md) | research | TOOL-aLeashedReaper-1 |
| [2026-12-23-prompt-TOOL-aLeashedReaper-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aLeashedReaper-1-fold.md) | research | TOOL-aLeashedReaper-1 |
| [2026-12-23-prompt-TOOL-aLeashedReaper-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aLeashedReaper-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aLeashedReaper-2-2-builder.md](../prompts/2026-12-23-prompt-TOOL-aLeashedReaper-2-2-builder.md) | log | — |
| [2026-12-23-review-TOOL-aLeashedReaper-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aLeashedReaper-1-diff-review-round1.md) | diff-review | TOOL-aLeashedReaper-1 |
| [2026-12-24-review-TOOL-aLeashedReaper-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aLeashedReaper-1-diff-review-round2.md) | diff-review | TOOL-aLeashedReaper-1 |

<!-- /gen:spec-records -->

## 1. Goal

The quick check of a pass counts fork sites over the touched shell files alone, so it misses each function a file takes from
a library that was not touched. It read one site fewer than the bar, and told a unit to lower a row the bar then failed.
This unit lets it scan the bar's own files and keep the findings that name a touched file.

## 2. Scope (IN)

- **S1** — `run_scan` runs each row's own command once, with no path added. Observed by AC1.
- **S2** — It keeps each finding that names a touched file, wherever in the line that name stands. Observed by AC2 and AC3.
- **S3** — A finding that names no touched file is not lost: one NOTE line gives their number and the first of them.
  Observed by AC4.
- **S4** — The narrowed try, its retry for a `*.test.sh`, and the branch for touched paths with no shell source are gone.
  The constant `GRADED_NOTHING` is removed with them. Observed by AC5.
  **Readers:** by name: `tools/run-gates/pass_shell.py`, whose `run_scan` is the one place that reads it. by value:
  NO VALUE READERS — the text it matched is compared nowhere else, and the scanner that prints it does not change.
- **S5** — The module's docstring, the header of `pass-legs.sh`, the run-gates README and the help page describe the one
  scan. Observed by AC5.

## 3. Non-goals (OUT)

- Any change to `tools/gate-lint/sh_hygiene.py`, to the two bar legs or to a row of the fork ledger.
- A red for a finding that names no touched file. Section 8 says why.
- A cached scan shared with the bar.
- Which files count as touched, and the remedy text of a kept finding.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The touched paths are appended to the row's command, which narrows what it scans | `tools/run-gates/pass_shell.py#run_scan` |
| A second run with no path follows where a touched `*.test.sh` graded nothing | `tools/run-gates/pass_shell.py#run_scan` |
| A finding is kept only when the line opens with a touched path and `:` | `tools/run-gates/pass_shell.py#run_scan` |
| The scan finds a sourced function only among the files it was given | `tools/gate-lint/sh_hygiene.py#scan_spawn_tree` |
| A malformed ledger row opens `line <n>:`, and it precedes every other finding | `tools/gate-lint/sh_hygiene.py#resolve_declaration` |
| Every other finding of the two scans opens with the path of the file it is about | `tools/gate-lint/sh_hygiene.py#check_registry` |

### The scan

`run_scan` runs the row's own command once under the row's ceiling, exactly as the bar runs it. So the two counts cannot
differ. The loop over tries goes. A scanner exit 2 is a refusal in every case, since a row that grades nothing in the quick
check now grades nothing in the bar too. The word `none` stays for a pass that touched no shell file.

### The filter

Each line under the findings header goes to one of two places:

| The finding | What is printed |
|---|---|
| names a touched path | `pass-legs: FINDING shell: <leg>: <finding>`, then its remedy, as today |
| names none | counted for one line: `pass-legs: NOTE shell scan — <leg>: <n> finding(s) name no touched file, and the bar reds on them; the first: <finding>` |

A path is named when it stands in the line as a whole path. The character before it is not a letter, a digit, `_`, `.`, `/`
or `-`, and neither is the one after it, except a `.` that ends a sentence. So `a/b.sh` is not found in `x/a/b.sh` or
`a/b.sh.bak`.

The NOTE moves no exit code and no verdict word.

### The three checks

1. **The cost fits.** The spawn scan took 7.1 s over the one file and 9.9 s over the bar's files (PINNED 2026-12-23, node a),
   so about a third more, once per pass that touches a shell file. The scans run after the runner. The clock held to the pass
   budget of `pass_legs.py` is read around the runner alone, so no budget figure moves. A row's own ceiling still bounds
   each scan.
2. **A finding about a touched file that opens with another path** is kept by the whole-line match. One case remains that
   the match cannot see: a changed library moves the count of an untouched file that sources it, and the line names that
   file alone. The narrowed scan never saw it either. It is counted in the NOTE, and named there when it is the first.
3. **A red of the ledger itself** that names no file, such as a row that does not parse, was dropped without a word. It is
   now in the NOTE. The scanner prints malformed rows first, so one is the finding the NOTE quotes. A malformed row that
   holds a touched path is kept as a finding.

### Inventory

None. No name is added.

### Files touched (estimate)

- `tools/run-gates/pass_shell.py`
- `tools/run-gates/pass-legs.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/README.md`
- `help/pass-legs.md`
- `memory/project/shell-role.txt`

`pass-legs.sh` changes in a comment alone, so its row stands. The suite's row is raised by the arms' lines through
`ratchet.py widen`, with its record. `TOOL-aLeashedReaper-1` edits all but the first of these files before it, which is why
this unit has the later order.

### Alternatives rejected

- **Teach the scan to pull in each sourced library.** A second answer to which files count, which could differ from the
  bar's again.
- **Add the libraries of the touched files to the paths.** The quick check would have to resolve `source` lines itself.

## 5. Production-readiness checklist

- security — N/A: it runs the command it ran, with fewer arguments.
- perf / scale — About 3 s more per pass that touches a shell file (PINNED 2026-12-23), outside the budget's clock.
- error / empty / loading states — A scan past its ceiling, or with an exit other than 0 or 1, reads refused, as today.
- observability — The NOTE names what the filter leaves out, which was silent.
- risks — A finding another file caused is no longer hidden. It is a NOTE and cannot red this pass.
- testing — Probes that call `run_scan`, and new arms in the suite that holds the pass-leg arms.
- migration — N/A: no stored shape changes.
- user docs — `help/pass-legs.md` and the run-gates README.

## 6. Acceptance criteria

The probe imports `tools/run-gates/pass_shell.py` and calls `run_scan` with the manifest row and a touched list. It changes
no tracked file. Where a case needs a finding, the row's ledger argument names a scratch copy of
`memory/project/spawn-idiom-sites.txt`.

- **AC1** — When a scratch ledger declares one site fewer than the tree for `tools/unattended/unattended.sh` at
  `pure-fn-subst`, `run_scan` prints the same FINDING line for the touched list of that file alone and for the list of that
  file and `tools/unattended/lib-unattended.sh`. The measured count in it equals the one `sh_hygiene.py --spawn-idioms`
  prints over the row's own arguments. Over the real ledger both lists read `clean`.
  Red when: a path is appended to the command.
- **AC2** — When a scratch repository holds one more fork site in a touched file than its ledger row declares, `run_scan`
  reads `red` and prints one FINDING line for that file, with the widen remedy after it. The site calls a function of an
  untouched library the file sources.
  Red when: the scan is narrowed again, or the filter drops the line.
- **AC3** — When `run_scan` runs a stub scanner that prints a finding that opens with another path and names the touched
  file later in the line, the finding is kept. When the line holds the touched path only as part of a longer path, it is not.
  Red when: the filter reads the start of the line alone, or matches part of a path.
- **AC4** — When the scratch ledger holds one row that does not parse, and the touched file has no finding, `run_scan` reads
  `clean` and prints one NOTE line that quotes that row's `line <n>:` finding.
  Red when: the finding is dropped with no line.
- **AC5** — When `grep -c "GRADED_NOTHING\|no shell source among" tools/run-gates/pass_shell.py` runs, it prints 0.
  `grep -c "over only the shell files" tools/run-gates/pass-legs.sh help/pass-legs.md` prints 0 for each, and
  `grep -c "name no touched file"` over `help/pass-legs.md` and `tools/run-gates/README.md` prints at least 1 for each.
  Red when: the deleted branch or a text about it is left.

## 7. Gates

The legs the touched files trip run through the pass-leg runner. The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `govkit selftest` · `shell hygiene (a fork spent on builtin work)` · `portability (shell lines only shrink)` · `docs` · `run-gates canary`

New arm: tools/run-gates/run-gates.test.sh · covers AC1 AC2 AC4 · in the shell-scan section: a touched file that sources an untouched library, and a ledger row that does not parse; staged by the touched paths appended again, and by the NOTE cut · FLOOR_ASSERTIONS up by the arms' assertions, with the section's skip count

Two older assertions of `TOOL-dEarlyRed` in that section, arm 14h2, are narrowed, because they read the whole output and the
NOTE of S3 now stands in it. The one that wants no line naming `fx/gone.sh` looks at FINDING lines alone, since the NOTE
quotes that row as its first finding. The one that wants no widen text after a shrink stops reading at the NOTE.

The suite starts only on the owner's typed opt-in, so its arms are written here and owed.

## 8. Open questions

- **F1 — what becomes of a finding that names no touched file?** (a) One NOTE line, no red. (b) A FINDING and a red.
  (c) Nothing, as today.
  RESOLVED (agent, 2026-12-23, delegated): (a). Under (b) a red another pass left would fail this one, and its remedy would
  ask this unit to edit a row that is not its own. Under (c) a broken ledger stays silent until the bar.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-prompt-TOOL-aLeashedReaper-1-brief`.
- rev-2 · 2026-12-23 · §7 · folds `2026-12-23-build-TOOL-aLeashedReaper-2-deviation-3`: two older assertions of the suite's
  shell-scan section are narrowed, since the NOTE of S3 stands in the output they read.

## 10. Reuse audit

This build has no reuse-scout record. The seam is `tools/run-gates/pass_shell.py#run_scan`, which the unit makes shorter.
For a second scan path no existing seam fits and none is needed: the bar's own row already names the right files. The
narrowing came with `TOOL-dEarlyRed-1`, and its retry with that unit's deviation record
`2026-12-14-build-TOOL-dEarlyRed-1-deviation-6`. The fault and the two repairs weighed are in
`2026-12-23-build-TOOL-aLeashedReaper-1-research-concept-tests`.

Recall terms used: pass_shell run_scan pathspec narrowed population spawn-idiom ledger touched sourced library graded-nothing
