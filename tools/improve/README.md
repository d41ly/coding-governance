# improve — is one commit a proven improvement?

<!-- gov:kit improve@1.0 -->

`prove.py` takes one commit, runs the old and the new code over the same inputs and prints one verdict. It never asks
who wrote the commit. `help/improve.md` is the page for a person who has a verdict in hand; this file is for a person or
a tool that changes or calls the command.

```bash
python <this kit>/prove.py <commit> [--repo <dir>] [--work <dir>] [--limit <seconds>] [--time] [--json]
```

It needs Python 3.12 or newer, for `sys.monitoring`, and git. It uses the standard library alone.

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

## What other tools may import

These names are the contract; a rename lands with its importers. A failure raises `Refused`.

| Name | Returns |
|---|---|
| `build_bench(repo, work, old, new)` | the bench: two copies, `HEAD` at `old` in both, the second holding `new`'s tree |
| `read_commands(bench, paths)` | `{path: [argv, ...]}`, the candidates, read at `old` |
| `measure_command(bench, side, argv)` | `(readings, reason)`: three observed runs, and None or why it does not qualify |
| `run_command(bench, side, argv)` | one reading: `exit`, `stdout`, `stderr`, `left`, `seconds`, `spawn`, `open`, `opens`, `lines`, `not_counted` |
| `check_judging_file(path)` | whether the path judges the change |
| `measure_commit(repo, commit, work)` | the object `--json` prints |

`side` is `old` or `new`. `opens` counts the opens of each path of the tree, so a file read more than once shows. The
caller of `build_bench` makes the work directory and removes it; `measure_commit` does both itself, unless it is handed
a bench.

## What it does not see

The head of `prove.py` lists it. Two more: a command that commits in its copy moves that copy's `HEAD` for later runs,
and a process that a finished run left behind is not ended.

## Its self-test

`selftest.py` commits one plant for each verdict to a small repository, then breaks one rule at a time and fails where
the verdict stays. It is withheld from adopters and runs as the held leg `improve selftest`. For one plant alone:

```bash
python -c "import selftest; print(selftest.run_plant('smaller'))"
```
