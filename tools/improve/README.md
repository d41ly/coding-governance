# improve — where to look, and is one commit a proven improvement?

<!-- gov:kit improve@1.0 -->

`prove.py` takes one commit, runs the old and the new code over the same inputs and prints one verdict. It never asks
who wrote the commit. `help/improve.md` is the page for a person who has a verdict in hand; this file is for a person or
a tool that changes or calls the command. `measure.py`, below, ranks the code files of a range, so that a look for an
improvement starts at the right ones.

```bash
python <this kit>/prove.py <commit> [--repo <dir>] [--work <dir>] [--limit <seconds>] [--time] [--json]
python <this kit>/measure.py <base>..<head> [--order aimed|plain] [--repo <dir>] [--work <dir>] [--budget <seconds>] [--json]
```

Each needs Python 3.12 or newer, for `sys.monitoring`, and git. Both use the standard library alone.

## How a commit is graded

1. The commit's one parent, its files and its `Class` and `Claims` trailers are read from the caller's repository, with
   `git --no-optional-locks`, so nothing is written there.
2. A commit that changes nothing, or edits a file that judges it, settles from the paths alone, before any copy is
   made: every later key of the result is null or empty.
3. Two copies are made under a fresh work directory. Both have `HEAD`, `main` and `origin/main` at the parent, and the
   second holds the commit's tree.
4. The commands of each touched Python file are found at the parent: each leg of `<prefix>/gate-legs.json` with subject
   `repo` that runs the file and is not held, then the file's own `--check` where its source holds that word. A touched
   code file with none settles `unproven`.
5. Each command runs three times on the old copy. It qualifies when each run ends within `--limit`, exits 0, leaves the
   copy as it was and equals the first. Then files it read are altered, one at a time, until two of the altered trees
   changed its output and three are kept. The new copy runs over the same trees, up to the first difference.
6. Reach, planted reds, counts and size are read, and last the time.

A **gate file** is a file whose name says so (`check-*`, a git hook, a file of the bar's runner, a CI workflow) or one
that a leg of the parent's manifest names. So a script with a leg of its own is a gate file. Each touched gate file owes
a **planted red**: one altered tree on which the old gate exits non-zero and the new gate gives the same exit and output.

## The output

```
prove: <commit10> · <verdicts>[ · gate] · <reason> · owed: <list, or none> · not counted: <n> child(ren) not Python
```

Progress goes to stderr. Exit 0 is proven, 1 any other verdict, 2 nothing was graded, with `prove: REFUSING · <why>` on
stdout. Under `--json` stdout holds one object, or nothing and the refusal goes to stderr:

| Key | Holds |
|---|---|
| `commit`, `parent`, `class`, `claims` | the two shas and the two trailers, empty where absent |
| `verdicts`, `proven`, `reason` | the list, whether it is a proven one, and the sentence behind it |
| `files`, `gate` | the touched paths, and those of them that are gate files |
| `manifest` | the manifest's path, or null where the parent has none |
| `commands` | per command: `path`, `argv`, `seconds`, `trees` (`tried`, `unfit`, `moved`, `used`), `red`, `work` |
| `passed_over` | per command that did not qualify: `path`, `argv`, `reason` |
| `reach` | `changed`, `reached` and `missed`, or null where the step was not reached |
| `size` | `code_lines` and `other_lines`, removed less added in Python files, or null |
| `speed` | `command`, `pairs`, `median`, `interval`, `reading`, or null where nothing was timed |
| `owed`, `not_counted` | what was not run, and the least number of children the counts miss |
| `node`, `python`, `params` | where and with what constants the run was made |

## How a range is measured

1. The changed files that exist at the head are read from git, less those that judge a change and those under `memory/`.
   A touch is a commit that is no merge and changed the file, in the thirty days before the head's own commit time.
2. The commands are found as `prove.py` finds them, at the head. A file with none is listed apart and never picked.
3. Under `aimed`, net lines, launches added and unused definitions are read from git and the source.
4. Under `aimed`, one bench runs each command three times at the head and three at the base, file by file in the order
   of touches, until the budget is spent. A file none of whose commands qualifies at the head joins the list of 2.
5. The files over a limit of `LIMITS` come first, by limits passed, then touches, then path. `plain` ranks by touches
   alone and takes no reading. The first four are the pick.

```
measure: <base10>..<head10> · <order> · <n> code files, <m> with a command · pick: <paths, or none: why>
```

Below that line stand a table and one line for each command, for each file with no command and for each reading not
taken. Exit 0 is an answer, an empty pick included. Exit 2 is `measure: REFUSING · <why>`, on stderr under `--json`.
There stdout holds one object:

| Key | Holds |
|---|---|
| `base`, `head`, `order` | the two shas and the order's name |
| `limits` | per key of `LIMITS`: `figure` and `source`, with the budget the caller gave |
| `files` | per ranked file: `path`, `gate`, `touches`, `over`, `net_lines`, `launches`, `unused`, `commands`, `not_read` |
| `pick` | the paths of the first four |
| `no_command` | per file: `path`, `touches`, `net_lines`, `reason` |
| `budget_reached` | whether a side was left unread for the budget |
| `empty` | null, or why the pick is empty |

A command holds `argv`, then `spawn`, `open` and `repeat`, each with `old`, `new` and `reading`, then `repeated`,
`not_counted` and `not_read`. `repeat` is the opens of a path past its first, over all paths. A figure that was not
taken is null and never 0, and `not_read` says why: per reading for a file, per `head` or `base` for a command. The same
range prints the same bytes where the counts repeat and the budget is not reached.

## What other tools may import

These names are the contract, in `prove.py` where no module is named; a rename lands with its importers. A failure raises `Refused`.

| Name | Returns |
|---|---|
| `build_bench(repo, work, old, new)` | the bench: two copies, `HEAD` at `old` in both, the second holding `new`'s tree |
| `read_commands(bench, paths)` | `{path: [argv, ...]}`, the candidates, read at `old` |
| `measure_command(bench, side, argv)` | `(readings, reason)`: three observed runs, and None or why it does not qualify |
| `run_command(bench, side, argv)` | one reading: `exit`, `stdout`, `stderr`, `left`, `seconds`, `spawn`, `open`, `opens`, `lines`, `not_counted` |
| `check_judging_file(path)` | whether the path judges the change |
| `measure_work(old_runs, new_runs, counts)` | per count: the readings of each side, and `lower`, `higher` or `same` |
| `measure_commit(repo, commit, work)` | the object `--json` prints |
| `measure.measure_range(repo, base, head, order, work, budget)` | the object `measure.py --json` prints |

`side` is `old` or `new`. `opens` counts the opens of each path of the tree, so a file read more than once shows. The
caller of `build_bench` makes the work directory and removes it; `measure_commit` does both itself, unless it is handed
a bench.

## What it does not see

The head of each module lists it. Two more for `prove.py`: a command that commits in its copy moves that copy's `HEAD` for later runs,
and a process that a finished run left behind is not ended.

## Its self-test

`selftest.py` commits one plant for each verdict to a small repository, then breaks one rule at a time and fails where
the verdict stays. The same repository holds the planted ranges of `measure.py`, with stand-ins of their own. It is
withheld from adopters and runs as the held leg `improve selftest`. For one plant or one range alone:

```bash
python -c "import selftest; print(selftest.run_plant('smaller'))"
python -c "import selftest; print(selftest.run_range('limits', budget=0))"
```
