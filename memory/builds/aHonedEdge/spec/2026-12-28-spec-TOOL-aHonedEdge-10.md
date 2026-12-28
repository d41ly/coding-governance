# TOOL-aHonedEdge-10 — the proof sees each file a command leaves, and each figure it prints

**Status:** CLOSED · rev-2 · 2026-12-28 · node a · Tier-2 · base a030d58b · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md](../build/2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-28-build-TOOL-aHonedEdge-10-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aHonedEdge-10-acceptance-ledger.md) | log | — |
| [2026-12-28-build-TOOL-aHonedEdge-10-deviation-14.md](../build/2026-12-28-build-TOOL-aHonedEdge-10-deviation-14.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-10-deviation-15.md](../build/2026-12-28-build-TOOL-aHonedEdge-10-deviation-15.md) | deviation | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-10-1-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-10-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-10-2-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-10-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-10-fold.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-10-fold.md) | research | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-10-spec-brief.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-10-spec-brief.md) | research | — |
| [2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md](../reviews/2026-12-28-review-TOOL-aHonedEdge-10-diff-review-round2.md) | diff-review | TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/improve/prove.py` calls two runs equal where they are not: it compares left files by name and in one direction,
and it blanks every printed duration. After this unit a dropped or changed write and a changed figure read
`behaviour-changed`. This repairs items B1 and H6 of the closing review, round 1.

## 2. Scope (IN)

- **S1** — What two runs leave behind is compared in both directions, name by name with repeats counted, and then by
  contents. Observed by AC1, AC2 and AC3.
- **S2** — A run leaves an entry for each file it made, rewrote or removed, the file altered before the run included.
  Observed by AC1, AC2 and AC4.
- **S3** — The files that git keeps for itself with stat data or times give no contents to the comparison. The index is
  compared by the entries a run changed. Observed by AC2 and AC5.
- **S4** — Each file of `.git` that a run rewrote or took away is put back before the next run, `objects` apart. No file or
  folder of a run stays in `.git`. Observed by AC4 and AC5.
- **S5** — A duration is taken out of the comparison only where the old side's three runs on the unaltered tree already
  gave different ones at that place. Observed by AC1, AC2 and AC6.
- **S6** — Contents and streams are compared without loss: line ends and bytes that are no UTF-8 count. Observed by AC4.
- **S7** — Seven plants, one control, their stand-in and the direct arms in `tools/improve/selftest.py`.
  Observed by AC1, AC2, AC3, AC4, AC5 and AC6.
- **S8** — A grading takes no more runs than before, and the time the contents add is measured on this repository's own
  tree. Observed by AC7.
- **S9** — The module head, `tools/improve/README.md` and `help/improve.md` say what is compared and what is not seen.
  Observed by AC8.

## 3. Non-goals (OUT)

- Which files judge a commit, which count as a gate, and what counts as a planted red. TOOL-aHonedEdge-11 has them.
- Another run of either side, a new option, a new key of `--json`, or a new bound.
- `.git/objects`. It is neither read nor put back, as today.
- Ending a process that a finished run left behind.
- An edit of a closed spec of this build. AC3 of TOOL-aHonedEdge-7 states the older shape of `left` and stays as it is.
- The regrading of the trial's kept commits.

### Edges

- **consumes-from** `TOOL-aHonedEdge-7` — the folder step of `run_command`; without it a listing of `.git` differs
  between the two copies
- **hands-off** external — the regrading of the trial, by
  `memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-4-regrade-brief.md`

## 4. Design

Every function named here without a file is in `tools/improve/prove.py`. REVIEW is
`memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`. The fix of B1 is the
skeptic's corrected one, and the fix of H6 is the finder's, which the skeptic judged sound.

### Data model

`left` of a reading becomes a sorted list of pairs `(name, text)`:

| What the run did | Name | Text |
|---|---|---|
| made or rewrote a file outside `.git` | its path | its contents |
| removed a file outside `.git` | its path and `, removed` | empty |
| made or rewrote a file under `.git` | its path, with digits and long hex as `#`, as today | its contents |
| removed a file under `.git` | that path and `, removed` | empty |
| made or removed one of git's own files | the same names | empty |
| rewrote one of git's own files | no entry | |
| changed the entries of the index | `.git/index` | one line per entry, `- ` for each gone and `+ ` for each new |

Git's own files are the paths that the constant `GIT_OWN` matches. The copy's index is one of them, and its entries stand
in the last row:

```
^\.git/((worktrees/[^/]+|modules/.+)/)?(index|sharedindex\.\w+|FETCH_HEAD|logs/.*)$
```

The text goes through `derive_text`, so the paths of the copy and of the temp directory are replaced. A symbolic link's
contents are its target. A path that git lists as a folder is a repository of its own, and its text is empty.

The reading holds the text and no digest. S5 decides after the run which durations are clocks, and a digest taken before
that could not leave them out.

### Reading what a run left

`scan_copy` keeps its walk of `.git`, but a link to a folder counts as one file of `.git` and the walk stops there. It
keeps its one status call, which becomes
`git status --porcelain -z --no-renames -uall --ignored`. Under `-z` no name is quoted and no line has two paths. It
returns three things:

1. a mapping from each path the status lists to its bytes, or to None where nothing stands there;
2. a mapping from each file of `.git` to its bytes and its modification time;
3. the set of folders of `.git`, as today.

The status only names candidates, and its two letters are not compared. A path gets an entry unless it was listed before
the run and holds the same bytes now. So the altered file counts where the command rewrote it, and also where the command
repaired it and the status lists it no longer. A file that only the index disagrees with is
listed too, and disqualifies its command, as today. A file the commit itself touches stands in the new copy's status
before the run and gets no entry.

A new function, `derive_left`, builds the pairs from the two scans. `run_command` then restores `.git` in this order: the
fresh files go, the new folders go, the missing folders come back, and each file whose bytes differ or that is gone is
written with its old bytes and its old modification time.

Where the bytes of `.git/index` changed, `git ls-files -s` runs once before the index is put back and once after. The two
lists give the changed entries. Only the difference is kept, because the two copies hold different trees from the start.
Where the bytes are equal, neither call runs.

`measure_command` keeps its rule: an entry whose name does not start with `.git/` means that the command leaves the copy
changed. A failed write or read raises `OSError`, which already ends the grading with exit 2.

### Comparing

`scan_difference(old, new, clocks=frozenset())` compares exit, stdout and stderr as today, then `left`:

1. A name that the new side has more often reads `left behind: <name>`.
2. A name that the old side has more often reads `left behind by the old side alone: <name>`.
3. With equal names, the first pair whose texts differ reads `<name> line <n>: old ..., new ...`, in the form the two
   streams have.

Each text first loses the durations in `clocks`, and no other. With no clocks, everything is compared as it stands.

### Durations

`NORMALISE` goes. Its two patterns become one, `DURATION`, with the same reach. `derive_text` no longer applies it.

- **Readers:** by name: `tools/improve/prove.py`, which alone spells `NORMALISE` in code. by value: NO VALUE READERS — the
  constant is no part of `params` or of any printed key.

A **place** of a duration is a pair: the line with each duration as `<TIME>` and each other run of digits as `#`, and the
number of the duration within that line. `scan_durations(line)` yields each match with its place.

- `derive_clocks(runs)` collects, for each run, the durations of each place over both streams and all left texts. It
  returns the places whose lists differ between two of the runs.
- `remove_clocks(text, clocks)` replaces the durations at those places by `<TIME>`.

`measure_command` compares each run with the first under `derive_clocks` of those two, so a command that prints its own
time still repeats itself. `read_old_side` keeps `derive_clocks` of the three runs as `clocks` beside `runs`. It passes
them on where it asks whether a tree moved. `run_new_side` and `measure_speed` pass the same set.

So `took 0.012 s, a run may take 300 s` loses its first figure and keeps its second. The digits in a place are blanked so
that `rows 40 in 3 s` still names the clock of `rows 39 in 4 s` on an altered tree. The `40` itself is compared, because
only the durations are replaced. Runs on different trees are no evidence: an altered limit file moves a printed limit too.

### Lossless text

`derive_text` decodes with `backslashreplace` in place of `replace`, so two different bytes that are no UTF-8 stay
different. It no longer turns `\r\n` into `\n`. Both copies run on one machine, so a line end that differs is the commit's.

### The plants

`FILES` of the self-test gains `stamp.py` under the tool root, with a `--check` and no leg:

```python
import os
import pathlib
import subprocess
import sys
import time

if sys.argv[1:] != ["--check"]:
    sys.exit(1)
start = time.perf_counter()
path, git = pathlib.Path("data/rows.txt"), pathlib.Path(".git")
good = "".join(f"row{n}\n" for n in range(40))
text = path.read_text(encoding="utf-8") if path.exists() else ""
rows = text.split()
(git / "seen").write_text("yes\n", encoding="utf-8")
for name in ("stamp-1", "stamp-2"):
    (git / name).write_text(f"{len(rows)}\n", encoding="utf-8")
with open(git / "config", "a", encoding="utf-8") as handle:
    handle.write(f"# {len(rows)} rows\n")
if text != good:
    pathlib.Path("report.txt").write_text(f"{len(rows)} rows\n", encoding="utf-8")
    path.write_text(good, encoding="utf-8", newline="\n")
os.utime(".gitattributes")
subprocess.run(["git", "status", "--porcelain"], stdout=subprocess.DEVNULL)
count = len(rows)
print("rows", count, rows)
print(f"took {time.perf_counter() - start:.6f} s, a run may take 300 s")
```

The `os.utime` makes `git status` write the index with new stat data in every run, so a raw comparison of the index fails
the control. The append to `.git/config` differs from run to run unless the file is put back.

**Shorter** below is one edit: the line `count = len(rows)` goes, and the print names `len(rows)` itself.

| Plant | Edits | Reason holds |
|---|---|---|
| a status and a clock (the control) | shorter | `each part`, with `proven-smaller` |
| a write dropped | the `seen` line goes | `left behind by the old side alone: .git/seen` |
| a write with other contents | `yes` to `no`, shorter | `.git/seen line 1` |
| one of two numbered files dropped | the loop names `stamp-1` alone, shorter | `left behind by the old side alone: .git/stamp-#` |
| a file of .git rewritten otherwise | the appended line drops its count, shorter | `.git/config line` |
| a report on a fault dropped | the `report.txt` line goes | `left behind by the old side alone: report.txt` |
| an altered file no longer repaired | the `path.write_text` line goes | `left behind by the old side alone: data/rows.txt` |
| a printed limit changed | `300 s` to `900 s`, shorter | `stdout line 2` |

Each plant but the control wants `behaviour-changed`. A probe on 2026-12-28 graded all eight with the code of
`8f3fbd1e36`: each one read `proven-smaller`, two of them with `proven-less-work`, PINNED.

`BREAKS` gains one row for each of the seven, `scan_difference` broken by one stand-in, `scan_one_way(old, new, *_)`. It
puts the old comparison back: exit and streams with every duration blanked, then the names that only the new side has.

Existing arms that move with the shapes: the stand-ins of `scan_difference` take any arguments, the plant
`a file left for the next run` wants `left behind: rows.cache`, and `check_runs` reads
`[(".git/planted/deep/row", "")]`.

### Direct arms

They join `check_runs`, before its timeout case, over the bench it has. A command that touches a file outside `.git` is
followed by `remove_changes`.

1. A command that appends to `.git/config` and removes `.git/refs/remotes/origin/HEAD`, run twice on one side, gives two
   equal `left` lists that name both files. The bytes of both files are what they were.
2. A command that writes `.git/seen` with the byte `ff`, and one that writes `fe`, differ. So do `a\r\n` and `a\n`.
3. `os.utime` on a tracked file and then `git status` leaves nothing, and the index's bytes are what they were.
4. `git update-index --cacheinfo` with another blob for `data/rows.txt` gives a `.git/index` text with one `- ` and one
   `+ ` line, beside an entry for `data/rows.txt`, which the status now lists. The index's bytes are what they were.
5. `derive_clocks` over three planted readings that print `took 0.1 s of 300 s`, `took 0.2 s of 300 s` and
   `took 0.1 s of 300 s` holds one place, and `scan_difference` under it reports `of 900 s` and passes `took 0.7 s`.
6. A command that makes `.git/link`, a link to the folder `data`, leaves the one entry `.git/link`. After the run the link
   is gone and `data/rows.txt` is still there.

### What the documents say

The README gains one short section, "What is compared", with the rules of S1 to S5. Its row for `run_command` says that
`left` holds pairs, and its section on what is not seen loses the sentence on a command that commits, which
`HEAD` put back makes false. The verdict table of `help/improve.md` says that a dropped file, other contents or another
printed figure is a changed behaviour. The module head lists each blind spot below, and the page the ones a user can meet:

- a file left outside the copy, the run's temp directory included, which is emptied and not compared;
- `.git/objects`, and the contents of git's own files under `.git`;
- a file's time or mode, an empty folder, and what stands inside a repository the command made;
- a tracked file rewritten at the same size with its old time put back, which git does not list;
- the figure of a clock itself, at a place the old side's runs showed to vary.

Two cases read as changed or as not repeating although behaviour may be the same: a clock whose line first appears on an
altered tree, or that printed one figure in all three old runs, and a command that commits, whose ids hold the time.

### Inventory

In `prove.py`: the constants `DURATION` and `GIT_OWN`, and the functions `read_content`, `derive_left`, `scan_durations`,
`derive_clocks` and `remove_clocks`. In `selftest.py`: `STAMP_PY` and `scan_one_way`. The `py.function` cell of
`.lexicon.conf` grades the functions, each led by a verb the two files already use.

### Migration

`left` is part of the contract the kit's README states. `tools/improve/measure.py` and `tools/improve/improve.py` do not
read it, and the kit has not landed on the default branch, so its version stays.

### Files touched (estimate)

`tools/improve/prove.py` · `tools/improve/selftest.py` · `tools/improve/README.md` · `help/improve.md` ·
`memory/map/generated/symbols.json`

### Bug classes

- `containment-tested-one-way` — the class of B1; both directions need a plant of their own
- `normaliser-hides-a-changed-figure` — the class of H6; the digits in a place, the line ends and the undecodable bytes
  are the same trap once more
- `fixture-passes-by-finding-nothing` — a plant whose write never happens would read as unchanged, so each asserts the
  name or the line in its reason
- `staged-break-substitutes-a-synthetic-value` — the stand-in has to be the old comparison itself and no simpler one
- `two-answers-to-one-question` — the module head, the README and the help page state the same limits

### Alternatives rejected

- A digest of each file beside its name, as the review words it. The duration rule needs the text after the run, and the
  text also gives a reason that shows the line.
- A raw digest of `.git/index`. The skeptic refuted it: `git status` alone would read as a change.
- Comparing the status letters too. The new copy lists the commit's own files as staged, so one rewrite of such a file has
  other letters there and equal contents.
- Building the copies again after each run to restore `.git`. It costs a checkout per run.

## 5. Production-readiness checklist

- security — no new command, input or write outside the work directory. The files put back are the copy's own.
- perf / scale — one bench of this repository, 24286 tracked files, node a on 2026-12-28, PINNED: the ten files of `.git`
  hold 3.7 MB and take 3 ms to read, beside 330 to 480 ms for the scan of today. The two `ls-files` calls took 0.4 to
  0.8 s each, and they run only where a command wrote the index.
- error / empty / loading states — a file that cannot be read or put back refuses the grading with exit 2.
- observability — the reason names the file and the line, or the side that alone left it.
- risks — more commits read `behaviour-changed`, which is the safe side. A command that leaves a file of several hundred
  megabytes holds it in memory for each kept reading.
- testing — AC1 to AC6, and the stand-in of AC3.
- migration — N/A — the kit has not landed, and no stored data holds a reading.
- user docs — `help/improve.md`.

## 6. Acceptance criteria

The builder observes AC1 to AC6 by `python -B -c "import selftest; ..."` from `tools/improve`, by direct calls of
`run_plant` and `check_runs`. The fixture took 7 seconds and a plant 4 to 10 on node a on 2026-12-28, PINNED, with the
ranges left out.

- **AC1** — When `run_plant` grades the seven plants of §4, each reads `behaviour-changed` and its reason holds the words
  of the table.
  Red when: only the names of the new side are asked for, contents are not compared, or every duration is blanked.
- **AC2** — When `run_plant` grades `a status and a clock`, it reads `proven-smaller`, and `passed_over` is empty.
  Red when: the index is compared by its bytes, `.git/config` is not put back, or no duration is taken out.
- **AC3** — When `run_plant` grades each of the seven with `broken='scan_difference'`, `proven` is true.
  Red when: the stand-in is replaced by the shipped function, or a plant changes something the old comparison saw.
- **AC4** — When `prove.run_command` runs the commands of direct arms 1 and 2, the two `left` lists of arm 1 are equal and
  name `.git/config` and `.git/refs/remotes/origin/HEAD, removed`, both files hold their old bytes, and
  `prove.scan_difference` reports each pair of arm 2.
  Red when: a rewritten file stays, a removed one is not brought back, or the text loses a byte or a line end.
- **AC5** — When `prove.run_command` runs the commands of direct arms 3 and 4, `left` is `[]` for the first. For
  the second it names `.git/index`, with its two lines, and the file whose entry changed. The index's bytes are the same before and after both.
  Red when: git's own files give contents, the index's entries are not read, or the index is not put back.
- **AC6** — When `prove.derive_clocks` reads the three readings of direct arm 5, it returns one place. Under it
  `prove.scan_difference` returns None for `took 0.7 s of 300 s` and a reason for `took 0.1 s of 900 s`.
  Red when: a line is blanked whole, or each duration of a line with a clock is.
- **AC7** — When the control is graded on a fresh bench, `bench["runs"]` rises by 12, three runs and three altered trees on
  each side, as it does at `8f3fbd1e36`. When `scan_copy` of that commit and of the built tree each run ten times in turn
  over one copy of this repository, the median rises by less than 0.1 s. The acceptance ledger holds both medians.
  Red when: a run is added to find the clocks, or the scan reads the whole tree or `.git/objects`.
  cost: one bench of this repository, about 75 seconds on node a on 2026-12-28, PINNED.
  figure: 12 is DERIVED from `work_runs` and `trees`; 0.1 s is PINNED.
- **AC8** — When `git grep -nE "NORMALISE|moves that copy's" -- "*improve/*.py" "*improve/README.md" help/improve.md` runs, it
  prints nothing. When `git grep -nE "objects|temp directory|empty folder|clock" -- "*improve/prove.py"` runs, its first
  lines are in the module head, one for each of the four. The README and the page name `.git/objects` and the clock.
  Red when: a document keeps the old sentence, or a blind spot of §4 stands in no document.

## 7. Gates

`improve selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `recall floor` · `recall floor arms`

The close runs these. The leg `improve selftest` waits for the owner's typed opt-in, so each arm is observed RED and then
GREEN by a direct call. The plants and their breaks add about two minutes to a suite whose budget row leaves fifteen, so
that row stays.

New arm: tools/improve/selftest.py · covers AC1 AC2 AC3 · the seven plants graded under `scan_one_way`, the old comparison · none
New arm: tools/improve/selftest.py · covers AC4 AC5 AC6 · the direct arms of `check_runs` over `prove.py` of `8f3fbd1e36` · none

## 8. Open questions

- **F1 — How is a duration that an altered tree prints known to be a clock?** The three old runs on the unaltered tree are
  the only repeats, and an altered tree is run once a side.
  - (a) By its place: the line with its digits blanked, and the number of the duration in it. A line that first appears on
    an altered tree has no evidence, and is compared as printed.
  - (b) By its position in the output, the n-th duration. A tree that adds or drops a line moves every later one, and a
    limit can then take a clock's position.
  - (c) By a second old run on each altered tree. It is exact, and the brief allows no more runs than today.

  Recommendation: (a). It fails toward `behaviour-changed`, which is the side the review asks for.
  RESOLVED (agent, 2026-12-28, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-28 · initial draft, from B1 and H6 of 2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.
- rev-2 · 2026-12-28 · §4 · folds `2026-12-28-build-TOOL-aHonedEdge-10-deviation-14` and
  `2026-12-28-build-TOOL-aHonedEdge-10-deviation-15`. The blind spot is an empty folder, with no limit of place. A link to a
  folder counts as one file of `.git` and the walk stops there, with direct arm 6.

## 10. Reuse audit

The scout record `memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md` names the judge's
`run_command` and `scan_copy` as the seam, and they now stand in `prove.py`. This unit extends `prove.py#scan_copy`,
`prove.py#run_command`, `prove.py#scan_difference` and `prove.py#derive_text`, and the tables `PLANTS` and `BREAKS` of the
self-test. No second grader or runner is made.

Read by probe on 2026-12-28, with today's code over the fixture and the `stamp.py` of §4: the eight plants all read as
proven, and `.git/config` of the old copy held one appended line for each run so far. So a rewritten file does serve the
next run today.

The recall query found the class records of both items and the spec of TOOL-aHonedEdge-7, and no older rule on how to
compare what a command leaves.

Recall terms used: prove.py scan_difference run_command scan_copy left behind normalise volatile digest git index stat
behaviour-changed selftest plant.
