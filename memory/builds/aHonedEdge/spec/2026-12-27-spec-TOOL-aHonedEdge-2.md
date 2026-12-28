# TOOL-aHonedEdge-2 — the measurements: a build's touched files read by commands and ranked into one pick

**Status:** CLOSED · rev-2 · 2026-12-27 · node a · Tier-2 · base a030d58b · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-1-dossier-improve.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-dossier-improve.md) | research | TOOL-aHonedEdge-1 TOOL-aHonedEdge-3 |
| [2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md) | research | TOOL-aHonedEdge-1 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 |
| [2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-build-TOOL-aHonedEdge-2-acceptance-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-2-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-aHonedEdge-2-deviation-5.md](../build/2026-12-27-build-TOOL-aHonedEdge-2-deviation-5.md) | deviation | — |
| [2026-12-27-build-TOOL-aHonedEdge-2-deviation-6.md](../build/2026-12-27-build-TOOL-aHonedEdge-2-deviation-6.md) | deviation | — |
| [2026-12-27-build-TOOL-aHonedEdge-2-deviation-7.md](../build/2026-12-27-build-TOOL-aHonedEdge-2-deviation-7.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md](../build/2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 TOOL-aHonedEdge-16 |
| [2026-12-27-prompt-TOOL-aHonedEdge-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-1-brief.md) | research | TOOL-aHonedEdge-1 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 |
| [2026-12-27-prompt-TOOL-aHonedEdge-2-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-2-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aHonedEdge-2-2-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-2-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aHonedEdge-2-fold.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-2-fold.md) | research | — |
| [2026-12-27-prompt-TOOL-aHonedEdge-2-spec-brief.md](../prompts/2026-12-27-prompt-TOOL-aHonedEdge-2-spec-brief.md) | research | — |
| [2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md](../reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md) | diff-review | TOOL-aHonedEdge-1 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 |

<!-- /gen:spec-records -->

## 1. Goal

`python tools/improve/measure.py <base>..<head>` reads the code files a range changed, with commands only, and prints
one ranked pick: the files an improver is to read and why each is on the list. It gives the closing look an aim that
costs no agent tokens, and the plain look the trial compares it with.

## 2. Scope (IN)

- **S1** — The population: the changed code files that still exist at the head, less what judges a change and less the
  memory tree. A file with no command that can prove a change is listed apart and is never picked. Observed by AC3.
- **S2** — The readings from git and the source: net lines, process launches added, definitions nobody refers to.
  Observed by AC1 and AC9.
- **S3** — The readings from runs of the file's own commands at both ends: processes started, files opened, opens
  repeated. The counting is `prove.py`'s. Observed by AC1 and AC10.
- **S4** — One table of limits and budgets in the module, each with its source. Observed by AC1 and AC11.
- **S5** — The pick of four files: over a limit first, by limits passed and then by touches; the rest by touches.
  Observed by AC2.
- **S6** — `--order plain`, which ranks by touches alone and takes no reading. Observed by AC4.
- **S7** — A table for a person and one object under `--json`, the same bytes for the same range. Observed by AC5.
- **S8** — A reading that could not be taken says so with its reason, and an empty population is said in words.
  Observed by AC6 and AC7.
- **S9** — The repository is never written, and the work directory goes when the run ends. Observed by AC8.
- **S10** — The self-test gains the planted range and the stand-ins that break its rules. Observed by AC11.
- **S11** — The command's page section, usage row, runbook step, README and dossier. Observed by AC12.

## 3. Non-goals (OUT)

- Opening the improvement unit, its record and its policy keys, which are unit 3's.
- A stored baseline, a history of readings or an ask. Readings over code no build touches are dTendedCadence's.
- A verdict on a file. A limit says where to look, never that something is wrong.
- Timing. No time is printed, compared or ranked.
- Commands for files that have none, which stay with ask PLAY-aKeenWhetstone-6.
- A change to what `prove.py` accepts, its search for a removed definition's name included.

### Edges

- **consumes-from** `TOOL-aHonedEdge-1` — `build_bench`, `read_commands`, `measure_command`, `check_judging_file` and
  the readings they return; without them there is no run and no count
- **hands-off** `TOOL-aHonedEdge-3` — the pick and its readings, by `measure_range`, and their text, by `render_table`.
  The caller names the base, and after a merge of the default branch it names one that leaves the merged files out
- **hands-off** `TOOL-aHonedEdge-4` — both orders from one command, by `--order`

## 4. Design

One new module, `tools/improve/measure.py`, beside `prove.py` and importing it as a module of the same directory. A
function named here without a path is `prove.py`'s.

### Command line

```
python tools/improve/measure.py <base>..<head> [--order aimed|plain] [--repo <dir>] [--work <dir>] [--budget <seconds>] [--json]
```

| Argument | Default | Meaning |
|---|---|---|
| `<base>..<head>` | required | two revisions, the first an ancestor of the second; both are named |
| `--order` | `aimed` | `aimed` ranks by the limits, `plain` by touches alone |
| `--repo` | the current directory | the repository that holds the range |
| `--work` | the system temp directory | where the run's own fresh directory is made, as in `prove.py` |
| `--budget` | the table's | the seconds the runs may take together; `0` starts no run and makes no copy |

Exit 0 is an answer, an empty pick included. Exit 2 is a refusal, `measure: REFUSING · <why>`, on stdout, or on stderr
under `--json`. It refuses: a range that is not two revisions joined by two dots, an unknown revision, a base that is no
ancestor of the head, a shallow repository, a bare one, a `--work` inside the repository, a negative budget, a manifest
that does not parse, and a git call that fails or runs out of time. A shallow history would undercount the touches
without a sign of it.

### Flow

1. Resolve the top level of the repository, both shas and the ancestry. Every git call goes through `run_git`.
2. Read the population and each file's touches.
3. Make the work directory with `build_scratch_dir`, after `check_work`.
4. Write the head's manifest and the population's Python files into `<work>/head`, by `git cat-file blob`. Call
   `read_commands` and `read_manifest` with `{"old": <work>/head}`, since both read only that key's directory. So the
   commands are those of the head, the parent of any improvement, and no bench is needed to find them.
5. Under `aimed`, take the readings from git and the source.
6. Under `aimed`, with a budget above 0 and a file that has a command, make one bench with
   `build_bench(repo, work, base, head)` and take the readings from runs.
7. Rank, pick and print.

### Population and touches

The changed files come from `git diff-tree -r -z --numstat --text --no-renames --diff-filter=d <base> <head>`. A
renamed file reads as a new one. A path is in the population when it matches `PARAMS["code"]`, `check_judging_file` is
false for it, and it does not lie under `memory/`, whose files are records and are never improved.

A touch is a commit with at most one parent, reachable from the head, that changed the path in the thirty days before
the head's own commit time. One call gives them all: `git log --no-merges --since-as-filter=@<epoch> --name-only -z`. The
clock of the machine is never read, so the same range gives the same touches next year.

### Readings from git and the source

| Reading | How it is taken |
|---|---|
| `net_lines` | lines added less lines removed, from the numstat above |
| `launches` | matches of the replay script's `.py` launch pattern in the head's text, less those in the base's |
| `unused` | the names of module-level functions and classes whose word stands exactly once in the tracked text files outside `memory/` |

`net_lines` is also given for a file with no command. The other two are taken only where a command exists, and only a
Python file can have one. The replay counts launches over the lines of a diff; unchanged lines cancel, so the
difference of two whole texts is the same figure.

The words of the head's tree come from one `git grep -h -o -I -E '[A-Za-z_][A-Za-z0-9_]*' <head> -- ':(top,exclude)memory/'`,
counted once for all files. A name in a string, a comment or a page counts as a reference, so the reading misses some
unused code. It wrongly holds a name that is composed at run time. Read over the tree at `89e6825255` on 2026-12-27:

- 15 of 8955 definitions, in 4 of 305 files, PINNED; the call took 3.1 s, PINNED on node a
- 8 of the 15 are dispatched by a composed name in `tools/memory-tree/adopt_program.py`, PINNED

The names are printed, so a reader can dismiss them.

### Readings from runs

Files are read in the order of the plain pick, and a file's commands in the order `read_commands` gives them. For each
command, `measure_command` takes the head's side first and then the base's. Each run is bounded by the bench's limit,
which is `prove.py`'s default.

- **The head side does not qualify.** The command is `not read` with the reason, and the base side is not run. A file
  whose every command was tried at the head and none qualified moves to the `no command` list with the first reason:
  `prove.py` would pass each of them over, so no change to it could land.
- **The base side does not qualify, or the file is not in the base.** The head's figures are shown, the old ones are
  null, and no run limit is graded.
- **Both qualify.** `measure_work` grades each count over the three runs of each side, by its own rule: higher only
  where the least new count passes the greatest old one by more than the old side's spread.

The counts are `spawn`, `open` and `repeat`. `repeat` is derived from a reading's `opens`: over the paths opened more
than once, the opens past the first. `measure_work` gains the argument `counts=COUNTS`, so the same rule grades the
third count and no copy of it is made. The three paths opened most often at the head are named with their counts.

The budget is a clock that starts when the bench is ready, and it is looked at before each side of each command. A side
begun inside it finishes, so a run can pass the budget by three runs of the limit. Past it, each side left is `not read`
with the reason `the budget of <n> s was spent`, and `budget_reached` is true.

A `Refused` or an `OSError` raised while one command is measured is that command's `not read`, with the reason `prove.py
refused the run` and the detail on stderr. The next command is still read.

### Limits and budgets

One table, `LIMITS`, in the module. The first six are the limits, and each is passed at or above its figure.

| Key | Figure | Source |
|---|---|---|
| `net_lines` | 50 | `signal_net_lines` of the replay script, which priced plan D with it |
| `launches` | 1 | the same plan's second signal, any net new launch |
| `unused` | 1 | any unused definition |
| `spawn`, `open`, `repeat` | 1 | any increase over the range's own base, which is why no baseline is stored |
| `files` | 4 | the number of files each arm of the trial was given |
| `budget_seconds` | 1800 | the trial's four files: their commands took 255.3 s for one run each, six runs of each make 1532 s, rounded up. PINNED on 2026-12-26, from the `seconds` of the trial's pick file |
| `touch_days` | 30 | the build's brief |

For the three run counts the figure is graded per command: a file passes `spawn` when `measure_work` reads `higher` for
one of its commands. A limit counts once for a file, however many of its commands pass it.

### The orders

- `aimed` sorts by the number of limits passed, falling, then touches, falling, then path. A file with no limit passed
  has zero of them, so the files over a limit come first and the rest fill the budget by touches.
- `plain` sorts by touches, falling, then path. It takes no reading, starts no run and makes no bench, and every
  reading in its output is null. A file whose commands do not qualify can therefore be in a plain pick, which is what a
  closing look without measurements would meet.

The pick is the first four of the order. It leaves no file out for being a gate file, and says which ones are, by
`check_gate_file` over the head's manifest.

### Output

```
measure: <base10>..<head10> · <order> · <n> code files, <m> with a command · pick: <paths, or none: why>
```

Below it stands one Markdown table, a row for each file with a command in the order's rank: rank, file, `gate`, limits
passed, touches, net lines, launches and unused names. The picked rows are marked. Then one line for each command with
its counts, old and new, its repeated paths and its uncounted children; one for each file with no command; one for each
reading not taken; and, where it holds, one that says the budget was reached. Control characters are replaced as
`render_line` replaces them. Progress goes to stderr.

Under `--json` stdout holds one object:

| Key | Holds |
|---|---|
| `base`, `head`, `order` | the two shas and the order's name |
| `limits` | the table of the run, with the budget the command line gave |
| `files` | the ranked files that have a command, each as below |
| `pick` | the paths of the first four |
| `no_command` | per file: `path`, `touches`, `net_lines`, `reason` |
| `budget_reached` | whether a side was left unread for the budget |
| `empty` | null, or why the pick is empty: `the range changed no code file` or `no changed code file has a command that can prove a change` |

A file holds `path`, `gate`, `touches`, `over` (the limits passed), `net_lines`, `launches`, `unused`, `commands` and
`not_read`, which maps a reading to its reason. A command holds `argv`, `spawn`, `open` and `repeat`, each with `old`,
`new` and `reading`, then `repeated`, `not_counted` and `not_read`, which is null or a mapping of `head` or `base` to
its reason. `old` and `new` are the least of the three runs. A figure that was not taken is null and never 0.

A reason from `measure_command` is cut at its first colon, because what follows can quote output that differs from run to
run. No time, node, temp path or date of the run is printed. The same bytes twice therefore hold where the commands'
counts repeat and the budget is not reached, and the output says when it was.

### Inventory

The module `tools/improve/measure.py`. Its functions `read_range`, `read_population`, `read_touches`, `read_sources`,
`scan_unused`, `measure_files`, `derive_order`, `derive_over`, `measure_range`, `render_table` and `main`, led by verbs
of `.lexicon.conf`'s `VERBS` and graded by its `py.function` cell. `derive_over` returns the limits one file passes.
`measure_range(repo, base, head, order, work, budget)` returns the object `--json` prints; it and `render_table` are the
names other tools import. In `prove.py`, `render_plain`, the control-character rule taken out of `render_line`. In the
self-test, `run_range`. The usage row `script:{prefix}/improve/measure.py`. No leg, kit, version or conf key is added;
the lander mints the kit's version.

### The self-test

`selftest.py` gains a second table beside `PLANTS`: one planted range in the same fixture repository, its commits
dated, whose files each have a `--check`. `run_range(name, broken=None, **options)` measures one range and returns the
object, which is the direct check a builder uses.

| File of the range `limits` | What the range does to it | What has to be read |
|---|---|---|
| `long.py` | gains 60 comment lines | `net_lines` alone |
| `starts.py` | gains a launch in a branch no run takes | `launches` alone |
| `spare.py` | gains a function nobody names | `unused` alone |
| `forks.py` | its loop starts one process more | `spawn` alone |
| `reads.py` | opens one more file, once | `open` alone |
| `again.py` | opens the same file once more | `open` and `repeat` |
| `busy.py` | is changed by the most commits of those with a command | nothing |
| `fresh.py` | is new in the range | the head's counts, no run limit |
| `mended.py` | its check exits 1 at the base and 0 at the head | the head's counts, no run limit |
| `moody.py` | its check prints its process id at the base and not at the head | the head's counts, no run limit |
| `sour.py` | its check exits 1 at the head | the `no command` list |
| `bare.py` | has no command and more commits than `busy.py` | the `no command` list |

The range also changes a test, a fixture, a record under `memory/`, a file of the improve kit and a file it deletes.
Two more ranges hold a page alone and `bare.py` alone.

### Files touched (estimate)

`tools/improve/measure.py` · `tools/improve/prove.py` · `tools/improve/selftest.py` · `tools/improve/README.md`

`tools/govkit/usage.toml` · `tools/run-gates/selftest-budgets.txt`

`help/improve.md` · `help/README.md` · `WIRE-INTO-PROJECT.md` · `memory/map/features/improve.md`, with the map's
generated files and the dossier's prose record in this build's `build/` folder

### Bug classes

- `fixture-passes-by-finding-nothing` — a planted file whose command never ran would read no limit for the wrong reason
- `vacuous-any-over-an-empty-input` — no changed file, no command and no run must each be said and never read as zero
- `a-merge-of-the-default-branch-read-as-additions` — a range over a merge of the default branch holds its files too
- `degradation-known-but-unreported` — a spent budget and a command passed over change the pick
- `one-unreadable-item-voids-the-batch-verdict` — one refused run must leave the other files' readings standing
- `budget-row-not-remeasured-after-added-arms` — the suite gains arms, and its budget row is an estimate over the old ones
- `two-answers-to-one-question` — the counts, the code pattern and the judging pattern have one home, `prove.py`

### Alternatives rejected

- Finding the commands from a bench. The base's copy lacks the files the range added, and a range with no command would
  pay for two copies to learn that.
- `fan_in` over `build_reference_index` of the map kit for the unused definitions. It leaves out the defining file, so
  each helper used only at home would read as unused. It also walks the disk and not the head, and it would tie this kit
  to another.
- A run of each command once. The three runs are what tells a count that moves by itself from one the range raised, and
  what decides whether the command qualifies.
- Parsing the diff for the launches. It gives the same figure as two texts and needs a second reader of hunks.

## 5. Production-readiness checklist

- security — it runs the range's code as the caller, in copies, under `prove.py`'s environment rules. It opens no
  connection and pushes nothing. The page says to measure only a range you would run.
- perf / scale — git and the source take seconds. Each command costs up to six runs, and the budget bounds them
  together. One bench serves the range, and none is made where no run is due.
- error / empty / loading states — each refusal of §4 exits 2; an empty pick exits 0 with its reason; stderr names the
  command that is running.
- observability — `--json` holds each figure, each limit passed and each reason a figure is missing.
- risks — on a busy node the budget reaches fewer files, which then rank by git and source alone. The output says so.
  Both copies have `HEAD` at the base, so a command that compares with `HEAD` sees the whole range as a change.
- testing — the planted ranges of AC1 to AC8 and two landed ranges in AC9 and AC10.
- migration — N/A — a new command; no stored data, and `measure_work` keeps its result for its present callers.
- user docs — a section of `help/improve.md`, its line in `help/README.md`, and a step in the runbook section.

## 6. Acceptance criteria

- **AC1** — When `run_range("limits")` runs, `over` is `["net_lines"]` for `long.py`, `["launches"]` for `starts.py`,
  `["unused"]` for `spare.py`, `["spawn"]` for `forks.py`, `["open"]` for `reads.py`, `["open", "repeat"]` for `again.py`
  and empty for `busy.py`. `unused` names the added function, and `repeated` names the file `again.py` opens twice.
  Red when: `repeat` is taken from the number of opens alone, or a limit is compared with `>` and not `>=`.
- **AC2** — When `run_range("limits")` runs, `files` starts with `again.py`, each file over a limit stands before
  `busy.py`, files with as many limits stand by touches and then by path, and `pick` is the first four paths. The touches
  of `busy.py` leave out its one commit dated 40 days before the head.
  Red when: touches are sorted before the limits, or the window starts from today.
- **AC3** — When `run_range("limits")` runs, `no_command` holds `bare.py` and `sour.py`, the second with the reason
  `exit code 1`, and neither is in `files` or `pick`. The test, the fixture, the record under `memory/`, the improve
  kit's file and the deleted file are in no list.
  Red when: `check_judging_file` is not asked, or a file whose commands all fail stays in the ranking.
- **AC4** — When `run_range("limits", order="plain")` runs with `build_bench` replaced by a function that raises, it
  returns, `files` stands by touches and then by path, `busy.py` is first, `sour.py` is in `files`, and each reading is
  null.
  Red when: the plain order takes a reading, or drops a file for one.
- **AC5** — When `measure.py` runs twice over the range `limits`, stdout is the same bytes, once with `--json` and once
  without. `json.loads` reads the whole of the first and finds each key of §4's table.
  Red when: a reason holds the work directory's name, or progress goes to stdout.
- **AC6** — When `run_range("limits")` runs, `mended.py` shows new counts, null old ones and `not_read` with `exit code 1`
  under `base`, and `fresh.py` the same with `the file is not in the base`. With `budget=0` each command of the range is
  `not_read` for the budget, `budget_reached` is true, no copy is made, and `long.py` is still over `net_lines`.
  Red when: a count that was not taken is written as 0, or a refused run ends the whole command.
- **AC7** — When `measure.py` runs over the range that changes a page alone, it exits 0 and its one line says `the range
  changed no code file`. Over the one that changes `bare.py` alone it says that no changed code file has a command, and
  lists the file. Over `<head>`, `<base>...<head>` and `<head>..<base>` it exits 2 with `REFUSING`.
  Red when: an empty pick prints with no reason, or a range that runs backwards is measured.
- **AC8** — When `measure.py` runs over the range `limits` with `--work` at an empty directory, a digest of every file of
  the repository, `.git` included, is the same before and after, and the directory is empty again. The same holds when
  `measure_command` is replaced by one that raises `RuntimeError`.
  Red when: the head's files are written into the repository, or a copy is kept after an exception.
- **AC9** — When `measure.py 4994211b08^1..4994211b08 --budget 0 --json` runs here, `net_lines` of
  each listed file equals added less removed of `git diff --numstat --no-renames 4994211b08^1 4994211b08`. The pick is
  `tools/memory-tree/routed_commits.py`, `tools/run-gates/regen.py` and `tools/runtime/bindings.py`, in that order. The
  first two are over `net_lines` and `launches`, and seven files are in `no_command`.
  Red when: the population takes the judging files in, or the net of a file is its added lines.
  figure: PINNED — read on 2026-12-27 by a probe over the two commits, which do not move.
- **AC10** — When `measure.py 564de11a66^1..564de11a66 --json` runs here, `pick` is
  `tools/govkit/upgrade_steps.py`, over `net_lines`. Each of its commands holds counts for both sides or a reason, and
  `git status --porcelain` prints the same before and after.
  Red when: the bench is built at the wrong ends, or a reading that failed has no reason.
  cost: one bench and up to 12 runs of two commands, held by the budget; up to 45 minutes on a busy node.
- **AC11** — When `run_range` measures the range `limits` with one rule broken by a stand-in, the outcome its row names
  moves: `check_judging_file` that says no, `derive_order` that sorts by touches, `measure_work` that reads `same`, and
  `scan_unused` that finds nothing. `run_plant("more processes")` still reads `no-gain`.
  Red when: a stand-in is replaced by the function it stands for.
- **AC12** — When `python tools/govkit/docs_leg.py` and `python tools/codebase-map/gen_map.py --check` run over the tree
  with the new command, both exit 0, and `help/improve.md` shows the command with its anchor.
  Red when: the usage row and its anchor differ, or the dossier's generated files are stale.
  permission: a role that may not run these returns the need, and the main loop observes them at the close.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `recall floor` · `recall floor arms` · `improve selftest` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix`

The close runs these. A held suite runs only on the owner's typed opt-in, so each arm is observed RED and then GREEN by a
direct call of `run_range`. The budget row of `improve selftest` is written again from direct calls of the new parts and
says that it is an estimate.

New arm: tools/improve/selftest.py · covers AC1 AC2 AC3 AC4 AC6 AC11 · the planted range measured again under each stand-in that breaks a rule · none
New arm: tools/improve/selftest.py · covers AC5 AC7 AC8 · a temp path left in a reason, an empty pick with no reason, and a copy kept after an exception · none

## 8. Open questions

- **F1 — Which code pattern names the population?** The brief says the replay's, which holds this repository's own
  directories: `tools`, `skills` and `.githooks`.
  - (a) `PARAMS["code"]`, less what `check_judging_file` names and less `memory/`. It works in an adopter's tree, and a
    file it leaves out is one whose change `prove.py` refuses.
  - (b) The replay's pattern as written. An adopter whose code stands elsewhere would get an empty pick every time.

  Over four landed ranges read on 2026-12-27 the two gave the same files, but for two git hooks that (a) adds and one
  waiver reader that it leaves out. The hooks have no command, and `prove.py` refuses a change to the reader.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-27, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Where may a name stand for a definition to count as used?** `prove.py` accepts the removal of code no run
  reaches only where the name stands nowhere else in the tree, the memory tree included.
  - (a) The tracked text outside `memory/`. A record that names a function does not call it.
  - (b) The whole tracked tree, as `prove.py` asks. Read on 2026-12-27 it found none in some 9000 definitions, since a
    spec or a map file names each one. A reading that can only be empty tells nobody anything.
  - (c) Code files alone. It found 51 where (a) found 15, and those it adds are named in data files their readers use.

  With (a) a definition can be listed whose removal `prove.py` still reads `unproven`. The page says so.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-27, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — How are the run counts of a file new in the range graded?** It has no base, and the brief's limit is an
  increase over the base.
  - (a) The head's counts are shown and no run limit is graded. Its net lines grade its size.
  - (b) Against zero. Every new script would pass `open` with its first file and take the pick from files whose work
    really grew.

  Recommendation: (a).
  RESOLVED (agent, 2026-12-27, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-27 · initial draft.
- rev-2 · 2026-12-27 · §3 §4 · folds `2026-12-27-build-TOOL-aHonedEdge-2-deviation-5`,
  `2026-12-27-build-TOOL-aHonedEdge-2-deviation-6` and `2026-12-27-build-TOOL-aHonedEdge-2-deviation-7`. The inventory
  lists `derive_over` and `render_plain`. An `OSError` in one command is `not read`, as a `Refused` is. The range
  `limits` holds `moody.py`, whose reason at the base has a tail for AC5 to see cut. The §3 edge to `TOOL-aHonedEdge-3`
  names `measure_range` and `render_table`, which that unit consumes, and no longer the `--json` object or a git command.
  The inventory says that these two are the names other tools import.

## 10. Reuse audit

The seams are cited by the scout record
`memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-1-reuse-scout-a.md`. The git readings and the touches
follow `read_passes` and the ranking of `build_replay` in
`memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-3-replay.py`. The commands, the copies, the
runs and the counts are `tools/improve/prove.py`'s, imported.

Where this spec and the scout disagree: the scout sends the unused definitions to `fan_in` of
`tools/codebase-map/map_lib.py`. Its code subtracts each defining file, so a helper used only where it is defined reads
zero. §4's rejected alternatives say the rest. The replay counts a touch by a `Pass:` trailer, which an adopter's
commits do not carry; here each commit that is no merge counts.

Read by probe on 2026-12-27: the touches of thirty days take one git call of about 3.4 s here, and the call's first
commit lies inside the window, so `--since-as-filter` reads an epoch as meant.

Read by probe on the same day, over the range of AC10 with `prove.py`'s functions: the bench took 125 s, PINNED on
node a. `tools/govkit/upgrade_steps.py frozen` qualified at the head, in 88 to 122 s a run, PINNED. Its three runs gave
the same counts, 409 starts and 877 opens, PINNED. The base's side and the file's `--check` were not reached.

Recall terms used: touches ranking net lines process launches fan-in unreferenced definition repeated read opens budget
signal detector replay pick.
