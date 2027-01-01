# improve — where to look, and is one commit a proven improvement?

<!-- gov:kit improve@1.2 -->

`prove.py` takes one commit, runs the old and the new code over the same inputs and prints one verdict. It never asks
who wrote the commit. `help/improve.md` is the page for a person who has a verdict in hand; this file is for a person or
a tool that changes or calls the command. `measure.py`, below, ranks the code files of a range, so that a look for an
improvement starts at the right ones. `improve.py` runs both for one step of a build, before its closing review.

```bash
python <this kit>/prove.py <commit> [--repo <dir>] [--work <dir>] [--limit <seconds>] [--time] [--json]
python <this kit>/measure.py <base>..<head> [--order plain|aimed] [--repo <dir>] [--work <dir>] [--budget <seconds>] [--json]
python <this kit>/improve.py owed <slug> [--base <sha>] [--anchor <kind>] [--repo <dir>]
python <this kit>/improve.py open <slug> [--base <sha>] [--work <dir>] [--repo <dir>]
python <this kit>/improve.py settle <slug> [--work <dir>] [--apply <unit> | --drop <why>] [--repo <dir>]
```

Each needs Python 3.12 or newer, for `sys.monitoring`, and git. Both use the standard library alone.

## How a commit is graded

1. The commit's one parent, its files and its `Class` and `Claims` trailers are read from the caller's repository, with
   `git --no-optional-locks`, so nothing is written there.
2. A commit that changes nothing, or edits a **judging file**, settles from the paths alone, before any copy is made:
   every later key of the result is null or empty.
3. Two copies are made under a fresh work directory. Both have `HEAD` and the default branch of each remote at the parent, with
   the branch that `.governance/landing-branch` names there, if any, and the second holds the commit's tree. A declaration
   that names no branch of this clone is refused.
4. The commands of each touched Python file are found at the parent: each leg of `<prefix>/gate-legs.json` with subject
   `repo` that runs the file and is not held, then the file's own `--check` where its source holds that word. For a gate
   file up to two of the legs that reach it join them (below). A touched code file with none settles `unproven`.
5. Each command runs three times on the old copy. It qualifies when each run ends within `--limit`, exits 0, leaves the
   copy as it was and equals the first. Then files it read are altered, one at a time, until two of the altered trees
   changed its output and three are kept, and for a gate file until one is a planted red. The new copy runs over the same
   trees, up to the first difference.
6. Reach, planted reds, counts and size are read, and last the time.

### What judges a change

A code file judges where its name says so: a test, a fixture, the files of this kit. Any other file judges, unless a row of
`JUDGE_NOTHING` in `prove.py` says that it judges nothing. `<memory>` is the folder that `MEMORY_ROOT` names, at the parent:

| What judges nothing | Why |
|---|---|
| a file under `<memory>/map/generated/` | a gate compares it with a fresh render, so an edit of it loosens nothing |
| a `.tsv`, `.txt`, `.json`, `.jsonl`, `.log`, `.out` or `.patch` file in the `build/` folder of a build | the measured evidence of a build, which holds no rule of a gate |

### Gate files

`read_gates` takes the gate files as a closure at the parent. It starts from each file whose name says so (`check-*`, a git
hook, a file of the bar's runner, a CI workflow) and each file that a leg of the manifest names. Each tracked script that
the text of a gate file names, and each module it imports, joins, until nothing is added. A name in a comment counts. A
self-test names nothing, or each file it tests would be a gate. `chains` holds the way back from each touched gate file.

A commit that changes a **constant** of a gate file settles `does-not-apply` before a command runs, and the reason names the
line. The check, `scan_constant`, is a filter in front of the graded runs, which are the proof. It reads the two texts of the
file:

- **Outside any function** each target, a loop's included, has the list of the values bound to it, in source order. The
  lists are compared where a value holds a literal or a collection, or is itself a name or an attribute, so a fresh name
  with such a value is a change. The source of an import counts too. An import that only comes or only goes does not, a star
  import that comes apart.
- **In each function**, and in what stands in the module body and in each class body, the numbers, the uses of names from
  outside and the attributes of local names form one sequence in source order. In a module or class body every name counts.
  An outer name is keyed by where it comes from, so `lim.CAP` and an imported `CAP` are one. The function that is called is no
  use, and the object it is called on is one.
- **An expression that holds such a number, use or attribute is compared whole**, in front of what it holds. That goes for a
  comparison, an `and` or `or`, an operation, a `not` or a sign, a conditional expression, an augmented assignment, a slice
  and a keyword with its value. Of two that stand in each other the outer one counts.
- **Two differences pass**: what only goes, a number other than 0 and 1 apart, and 0s and 1s that only come.

What it does not see:

- a text, a truth value or a pattern in a function or outside any assignment, unless an expression compared whole holds it;
- an expression or a use that only goes, and a 0 or a 1 that alone comes or goes outside such an expression;
- another function called in place of one, a name of Python's own such as an exception in place of another, and an operation
  that holds only calls and plain local names;
- a local name exchanged for another where no number, outer name or attribute stands in the same expression, and with it the
  local name, the parameter or the place among a call's arguments that a number is given to;
- the statements around an expression: a branch turned round, a return that comes earlier;
- what a star import binds, and a limit that is read when the gate runs.

What it refuses although nothing is loosened: a number or a use that moves to another function, a comparison with a renamed or
an inlined variable beside a limit, and a fresh name with a value of its own.

**Dead code taken out of a gate file** reads `unproven`, also before a command runs. `scan_unnamed` finds a definition of the
module's own body that goes and that the rest of the old file does not name. That is no sign that nothing used it: a base
class, a decorator or a composed name may reach it, and another file may name it. A person can review that commit.

Each touched gate file owes a **planted red**: one altered tree on which its old code finds something, and on which the new
code gives the same exit and output. An altered tree is one only where all of this holds, in this order:

| Condition | The reason, where no tree meets all four |
|---|---|
| the old gate exits 1 | `the old gate passes` for exit 0, else `it refuses` |
| the file was altered in its content | `the file is gone or halved` |
| each changed old code line of the gate file ran on that tree | `a changed line did not run` |
| the output, clocks apart, is not the one the gate gives with that file deleted | `it prints what it prints without the file` |

The reason counts the trees by the first condition each one lacks. A commit that changes no old code line of the gate file
has no line to tie a red to, and reads `the commit changes no old line of it`. A commit that changes both the branch where
a gate passes and the one where it finds something cannot be proven, since no one tree runs both. It has to be split.

The **legs that reach** a gate file are graded after its own commands, two at most. Each is run once, twelve at most, to see
which lines of the file it runs. One that ran a line in the body of a changed function comes at once, and one that ran
another line, as an import does, waits until all were asked. A leg is a second witness: a difference it shows settles
`behaviour-changed`, and where fewer than two altered trees move its output it is listed in `passed_over`, takes no place
and takes no proof away. Beside a command that meets the bar, two such legs end the search. `owed` counts each leg that is
no command.

### A removed definition

A removed line that no run reached is passed over only where its outermost definition is an undecorated function or class
in the module's own body, its name stands nowhere in the new tree, and no Python file of the old or the new tree that is, names
or imports the module looks a name up that it composes (`check_composed_lookup`). A gate file is held to more, as said above.

## What is compared

Two readings are equal where the exit code, the output, the error output and what the run left behind are.

- **What a run left** is one entry for each file it made, rewrote or removed, a file altered before the run included. The
  entries are compared by name in both directions, with repeats counted, and then by contents. In a name under `.git` the
  digits and long hex are blanked, since git and many tools number such files.
- **The files git keeps for itself**, its index, its logs and `FETCH_HEAD`, hold stat data or times, so their contents
  are not compared. For the index of the copy, the entries the run changed are.
- **`.git` is put back** before the next run, `.git/objects` apart: each file the run made goes, and each one it rewrote
  or removed returns with its old bytes and time.
- **A printed duration** counts, unless the three old runs on the unaltered tree printed different ones at that place. A
  place is the line with its figures blanked and the number of the duration in it, so a limit beside a clock still counts.
- **Line ends and bytes that are no UTF-8** count. The paths of the copy and of the temp directory do not.

## The output

```
prove: <commit10> · <verdicts>[ · gate: <chain>[; <chain>]] · <reason> · owed: <list, or none> · not counted: <n> child(ren) not Python
```

A chain reads `<gate file> <- <the file that names it> <- ...` and ends at a file whose name or whose leg makes it a gate.

Progress goes to stderr. Exit 0 is proven, 1 any other verdict, 2 nothing was graded, with `prove: REFUSING · <why>` on
stdout. Under `--json` stdout holds one object, or nothing and the refusal goes to stderr:

| Key | Holds |
|---|---|
| `commit`, `parent`, `class`, `claims` | the two shas and the two trailers, empty where absent |
| `verdicts`, `proven`, `reason` | the list, whether it is a proven one, and the sentence behind it |
| `files`, `gate` | the touched paths, and those of them that are gate files |
| `chains` | per touched gate file: the paths from it to a file that is a gate by its name or by a leg |
| `manifest` | the manifest's path, or null where the parent has none |
| `commands` | per command: `path`, `argv`, `seconds`, `trees` (`tried`, `unfit`, `moved`, `used`), `red`, `work`; `red` is null for a file that is no gate file |
| `passed_over` | per command and per leg asked that is no grading command: `path`, `argv`, `reason` (below) |
| `reach` | `changed`, `reached` and `missed`, or null where the step was not reached |
| `size` | `code_lines` and `other_lines`, removed less added in Python files, or null |
| `speed` | `command`, `pairs`, `median`, `interval`, `reading`, or null where nothing was timed |
| `owed`, `not_counted` | what was not run, and the least number of children the counts miss |
| `node`, `python`, `params` | where and with what constants the run was made |

The `reason` in `passed_over` is one of these. Where no command is left for a gate file, the verdict's reason ends with the
first leg that did not qualify and why:

| Reason | What it says |
|---|---|
| `exit code <n>`, `it ran past <n> s`, `it leaves the copy changed: <path>`, `it does not repeat itself: <difference>` | the command does not qualify |
| `it runs no line of <path>` | the leg qualifies and does not use the gate file |
| `<m> of <n> altered trees changed the old output, 2 are needed` | the leg was compared and showed too little; it is no command |

## How a range is measured

The default order, `plain`, ranks by how often a file changed in thirty days and starts no command. `--order aimed` asks for
the readings and the limits: it alone runs the range's code, and it alone draws on `--budget`. One trial compared the two
orders, with two looks at each of three builds, and the measurements did not pay for themselves there, but the result turned
on how two commits were counted, so it is thin evidence.

1. The changed files that exist at the head are read from git, less those that judge a change and those under the memory
   root, which the conf files at the head name.
   A touch is a commit that is no merge and changed the file, in the thirty days before the head's own commit time.
2. Each file's own commands are found as `prove.py` finds them, at the head, and no leg that only reaches the file. A file
   with none is listed apart and never picked. The gate files are those of `read_gates` at the head.
3. Under `aimed`, net lines, launches added and unused definitions are read from git and the source.
4. Under `aimed`, one bench runs each command three times at the head and three at the base, file by file in the order
   of touches, until the budget is spent. A file none of whose commands qualifies at the head joins the list of 2.
5. `plain` ranks by touches, then path. Under `aimed` the files over a limit of `LIMITS` come first, by limits passed, then
   touches, then path. The first four are the pick.

Since `plain` runs nothing, it can pick a file whose command fails or does not repeat itself. No commit to such a file is
proven by that command.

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

## How a build's improvement step runs

1. **`owed`** answers from the policy key `improve.close`, the `improve:` key of the build's README at `--base`, and the
   record. A README the run could have written counts only where a prompt record at that base quotes the owner asking. The
   unattended driver asks it before it fires a closing review and before it records a round of one, and refuses both on
   exit 1 alone.
2. **`open`** picks from the build's own commits, from the fork off the default branch, or off the one that
   `.governance/landing-branch` names there, or from `--base`, by the `plain` order. With a pick it makes `<work>/clone`,
   with no remote, starts an empty state of the settling, and writes the record, the unit's micro-spec and the improver's
   task. An empty pick settles the record at once.
3. The main loop starts one `gov-builder` on the task and stops it at the limit.
4. **`settle`** plants each commit of the clone on the start by `git merge-tree`, grades it with `measure_commit` over one
   bench, and keeps each verdict in `gov/improve/<slug>.json` under the repository's common git folder, which the improver
   is not handed. That is no lock: its user can write there, and the log of the clone names the repository. The proven
   commits form an ordinary batch and a gate batch, which stands on the first. Each batch is graded again as a whole and
   becomes one unit.
5. **`settle --apply <unit>`** stages a batch where its unit is open, the index is empty and each of its files is what was
   graded, then compares the patch id. A gate batch that was graded on the ordinary one is staged only where each file of
   that one stands at `HEAD` as it was graded, so not before it landed, after a revert or over a later edit. The main
   loop commits it.

Under `improve.gates` at `owner` the gate batch gets no unit: it becomes `<date>-build-<unit>-improvement-gate.patch` and
one ask. The key is read twice, after the grading and once more by `--apply`. Where it reads `owner` only then, nothing is
staged, the batch is turned into the same patch and ask, and its unit is retired. `settle --drop <why>` ends the step: a unit
with no readable spec leaves the record, and each batch that did not land says why. While a unit is not CLOSED it refuses where
a file of the batch holds a staged change, or where the batch stands on the branch by the newest commit with its patch id, or
where git cannot tell. It names the ways out: commit the staged change or unstage it, set the spec to CLOSED or revert the
commit. The command it prints leaves the working tree alone, and beside a later edit that is not staged it prints none.

The record is `<date>-build-<unit>-improvement.md`, one per build. Its head has four lines, `State`, `Units`, `Range` and
`Outcome`, and its parts are the pick, the commits, the batches, the session and what is owed. `read_record` reads it back,
so its table columns are a format. The limits of the session, the commits and the grading stand in `LIMITS`.

`owed` prints `improve: not owed[ · <why>]`, `improve: done · <record>` or `improve: owed · <what is missing> · next:
<command>`. Exit 0 is not owed or done, 1 owed. Each verb exits 2 with `improve: REFUSING · <why>`.

## What other tools may import

These names are the contract, in `prove.py` where no module is named; a rename lands with its importers. A failure raises `Refused`.

| Name | Returns |
|---|---|
| `build_bench(repo, work, old, new)` | the bench: two copies, `HEAD` at `old` in both, the second holding `new`'s tree |
| `read_commands(bench, paths)` | `{path: [argv, ...]}`, the candidates, read at `old` |
| `measure_command(bench, side, argv)` | `(readings, reason)`: three observed runs, and None or why it does not qualify |
| `run_command(bench, side, argv)` | one reading: `exit`, `stdout`, `stderr`, `left`, `seconds`, `spawn`, `open`, `opens`, `lines`, `not_counted`; `left` holds sorted pairs of a name and its text |
| `check_judging_file(path, memory)` | whether the path judges the change; `memory` is the memory root, `memory` by default |
| `read_memory_root(read)` | the memory root; `read(name)` gives the text of a conf file, or None |
| `read_gates(repo, revision, legs)` | `(chains, names)`: per gate file its way to a marked one, and per file read the code files it names |
| `measure_work(old_runs, new_runs, counts)` | per count: the readings of each side, and `lower`, `higher` or `same` |
| `measure_commit(repo, commit, work)` | the object `--json` prints |
| `measure.measure_range(repo, base, head, order, work, budget)` | the object `measure.py --json` prints; `order` is `plain` by default, and `aimed` alone reads `budget` |
| `improve.render_task(clone, result)` | an improver's task for such an object, with its measurements where the order is `aimed` |

`side` is `old` or `new`. `opens` counts the opens of each path of the tree, so a file read more than once shows. The
caller of `build_bench` makes the work directory and removes it; `measure_commit` does both itself, unless it is handed
a bench.

## What it does not see

The head of each module lists it. For `prove.py` that includes `.git/objects`, a file left outside the copy, a file's
time or mode, an empty folder, the figure of a clock itself, and what the rules for gate files, constants and removed
definitions let through. One more: a process that a finished run left behind is not ended.

## Its self-test

`selftest.py` commits one plant for each verdict to a small repository, then breaks one rule at a time and fails where
the verdict stays. The same repository holds the planted ranges of `measure.py`, with stand-ins of their own. A second one
holds a planted build, and an improver played by a list of commits runs the step over it. The suite is withheld from
adopters and runs as the held leg `improve selftest`. For one plant, one range or one step alone:

```bash
python -c "import selftest; print(selftest.run_plant('smaller'))"
python -c "import selftest; print(selftest.run_range('limits', budget=0))"
python -c "import selftest; print(selftest.run_step('two')['record'])"
```
