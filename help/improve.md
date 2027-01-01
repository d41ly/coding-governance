# Proving an improvement

**What it is.** `prove.py` takes one commit that claims to make code smaller, faster or cheaper to run, and says whether
that is shown and whether behaviour stayed the same. It runs the code before and after the commit over the same inputs.
It does not ask who wrote the commit, and it changes nothing in your repository. <!-- usage: entry:improve -->

**It runs the commit's code as you, on your machine.** Prove only commits you would run yourself.

## Prove one commit

Name the commit, by any revision that has exactly one parent: <!-- usage: script:tools/improve/prove.py abb28e8e -->
<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->

```bash
python tools/improve/prove.py HEAD
python tools/improve/prove.py HEAD --work ../w --limit 900 --json
```

It prints one line, such as the one below, and exits 0 where the improvement is proven, 1 for any other verdict, and 2 where nothing was graded:

```
prove: 4be1c07d52 · proven-smaller · each part of the proof holds · owed: suite list selftest · not counted: 2 child(ren) not Python
```

- `--repo <dir>`: the repository that holds the commit. The default is the current directory.
- `--work <dir>`: where the copies are made. It has to lie outside the repository, and a short path helps on Windows.
  The copies go when the run ends.
- `--limit <seconds>`: how long a command may take before it is passed over. The default is 300.
- `--time`: time the change even where its commit message has no `Claims: speed` line.
- `--json`: one JSON object with every count, altered file and reason.

It can take long. Each command that exercises the change runs at least 12 times, and up to ten times more when timed.
Progress on stderr says which one is running.

## Find where to look

`measure.py` ranks the code files a range changed by how often each one changed in thirty days, and names the four to look
at first. It starts none of their commands, and it costs no agent tokens: <!-- usage: script:tools/improve/measure.py 57f9b362 -->
<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->

```bash
python tools/improve/measure.py main..HEAD
python tools/improve/measure.py main..HEAD --order aimed --budget 0 --json
```

It changes nothing in your repository. It exits 0 with an answer, also where the pick is empty and it says why, and 2 where
it refuses the range. Since it runs nothing by default, it can pick a file whose command fails or does not repeat itself. No
commit to such a file is proven by that command.

`--order aimed` measures the files too, and names the limits each one passes. **It runs the range's code as you**, in copies,
so ask for it only over a range you would run. One trial compared the two orders, with two looks at each of three builds,
and the measurements did not pay for themselves there, but the result turned on how two commits were counted, so it is thin
evidence.

Under `aimed` a file passes a limit where the range added 50 net lines or more, a process launch or a definition nobody
names, or where a command of the file now starts more processes, opens more files or opens one file more often. Files over a
limit come first, then the files changed most often in thirty days. A limit says where to look, never that something is
wrong.

- `--order aimed`: rank by the limits first. The default is `plain`, which ranks by how often a file changed and takes no
  reading.
- `--budget <seconds>`: how long the runs of `--order aimed` may take together. The default is 1800, and `0` starts none. The
  default order does not use it.
- `--repo`, `--work` and `--json` are those of `prove.py`.

The first revision has to be an ancestor of the second. After a merge of `main` into your branch, name
`$(git merge-base main HEAD)`, or the files that came with the merge are listed too.

- `not read` means a figure could not be taken, with the reason. It is never a zero.
- `no command` lists the files with no command of their own. They are never picked. `prove.py` can still prove a change to
  one that a gate uses, by a leg that reaches it.
- An unused definition is one whose name stands nowhere else outside the memory tree. A name composed at run time is listed
  wrongly. `prove.py` can still read the removal as `unproven`: it searches the memory tree too, and it excuses no
  method, no decorated function and nothing in a module that a file looks composed names up in.

## Let a build improve itself before its closing review

A build can owe one **improvement step**. Before the closing review, one agent looks once at the files `measure.py`
picked, in a scratch clone. `prove.py` grades each commit it made, and only proven ones reach the branch, with that build.

Ask for it with a dated line in the front matter of the build's README, `improve: 2026-12-27`. It counts where you landed
the README on the default branch. In a README a run wrote from your prompt it counts only where the prompt record quotes
you: "opt in to the improvement step for this build". Any other key is ignored, with the reason at the closing review.
<!-- usage: policy:improve.close 8ecb761b -->

| `improve.close` | What it does |
|---|---|
| `opt-in` | the default: a build owes the step where its README asks |
| `every` | each build owes it |
| `off` | none does, whatever a README says |

The unattended driver then fires no closing review until the step is done, records no round of one, and names the next
command. A review that ran before the step has to run again, since the step changes the code it read. That is the only
thing it blocks. A step that finds nothing, runs out of time or is dropped ends with a record, and the build
closes as it would have.

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->

```bash
python tools/improve/improve.py owed myBuild --base 0a1b2c3d --anchor default-branch
python tools/improve/improve.py open myBuild --base 0a1b2c3d
python tools/improve/improve.py settle myBuild
python tools/improve/improve.py settle myBuild --apply TOOL-myBuild-7
python tools/improve/improve.py settle myBuild --drop "the release cannot wait"
```

- `owed` prints one line and exits 0 for `not owed` and `done`, 1 for `owed`, and 2 where it cannot read. `--base` is the <!-- usage: script:tools/improve/improve.py#owed 8934135a -->
  commit the run started from, and `--anchor` how it was found: `default-branch`, `run-branch` or `local`.
- `open` picks the files of the build's own commits that changed most often, and measures none of them. It makes the clone <!-- usage: script:tools/improve/improve.py#open 773f0ab0 -->
  and writes the new unit's spec, the agent's task and the record. A second call prints the same steps and writes nothing.
- `settle` grades the commits and writes the record. It can take hours, so run it in the background. A stopped run goes on <!-- usage: script:tools/improve/improve.py#settle 2cd5feae -->
  where it was. `--apply <unit>` stages one proven batch for you to commit. It refuses where a file of the batch changed
  since, where the batch it was graded on is not on the branch, and where its unit is closed or dropped.
  `--drop <why>` ends the step, with or without a clone, a record or the unit's spec. With the unit still open it refuses while
  a file of the batch holds a staged change or the batch has landed, and says how to go on: commit the change or unstage it,
  close the unit or revert the commit. The command it prints keeps your files as they are.
- `--work <dir>` is where the clone is kept, `improve-<slug>` in the system temp directory by default, and
  `--repo` is that of `prove.py`. The grades are kept in your repository's own git folder, `.git/gov/improve/<slug>.json`,
  away from the clone the agent works in. `open` and `settle` exit 2 where they refuse.

Each command prints the steps that follow. The record, `<date>-build-<unit>-improvement.md` in the build's `build/` folder,
names each commit with its verdict and reason, kept or dropped.

### Who approves a gate change

A proven change to a gate file lands with no approval, in a commit of its own, so you can revert it alone. To decide each
one yourself, set `improve.gates` to `owner`. The change then stays off the branch as a patch file in the build's folder,
and one ask names it. The key counts at the moment the change would land: land `owner` after the grading, and
`--apply` keeps the change off the branch in the same way. <!-- usage: policy:improve.gates 8bcde6c4 -->

## The verdicts

| Verdict | What it means | What to do |
|---|---|---|
| `proven-smaller` | fewer lines of code, same behaviour | run what the line says is owed, then land it |
| `proven-less-work` | fewer processes started or files opened, same behaviour | the same |
| `proven-faster` | faster in five alternating pairs, same behaviour | the same; the time holds for your machine |
| `no-gain` | behaviour is the same, and nothing is better or a count is higher | drop the commit, or say what else it is for |
| `unproven` | a part of the proof is missing, and the line names it | add a command that reaches the line, or have a person review it |
| `behaviour-changed` | the same input gives another exit or output, a printed limit such as `300 s` included, or a file is dropped, added or left with other contents; the line shows the first difference | fix the commit, or land it as a change of behaviour |
| `does-not-apply` | the commit is empty, edits a test, a fixture, this tool or any file that is no code, or changes a constant of a gate file; the line names the file or the line | split the commit: what judges a change cannot be part of it |

The three proven verdicts combine, as in `proven-less-work + proven-smaller`.

## Gate files

The line says `gate` when the commit touches a check, and how the file came to be one:

```
gate: tools/policy/policy.py <- .githooks/pre-commit
```

A check is a script that `gate-legs.json` names, a git hook or a `check-*` file, and each script that one of them names or
imports. The legs that use such a file run as well, two at most, and those that run the changed function come first. A leg that
shows a difference decides the verdict. One that shows too little takes no proof away. `--json` lists each leg that did not
count under `passed_over`, with the reason: it failed, it runs no line of the check, or it showed too little.

A check that never fails proves nothing, so its commit owes one thing more, a **planted red**: an altered input on which the
old check finds something and the new one says the same. The command looks for one itself. `no planted red for <path>`
means it found none, and the commit reads `unproven`. The line counts what each altered input lacked:

- `the old gate passes`: the check found nothing wrong with it.
- `it refuses`: the check stopped with another exit than 1, or crashed. It could not read its input, so its rule never ran.
- `the file is gone or halved`, `it prints what it prints without the file`: the same, seen another way.
- `a changed line did not run`: the check failed before it came to the lines the commit changed. A commit that changes both
  what a check does when it passes and what it does when it finds something always reads so: split it.
- `the commit changes no old line of it`: nothing old was changed, so no failure can be tied to the commit.

Dead code taken out of a check reads `unproven` as well: `<name> goes, and the rest of the file does not name it`. The command
cannot tell from the text that nothing reaches such a function or class. Have a person review that commit.

`no command exercises <path>` ends with `<leg>: exit code 1`, or another reason, where a leg uses the check and failed. Mend
that leg, or name a command that works.

A commit reads `does-not-apply` where it changes a constant of a check. This is a filter in front of the graded runs, which are
the proof. It reads the text of the check before and after the commit, and refuses a change of:

- the value of a name outside any function: a limit, a list or a pattern, another name put in its place, another import, and a
  new name with a value of its own;
- a number, or a name from outside the function that uses it, and their order;
- a comparison, an `and`, an `or`, a `not`, a calculation, a slice or a named argument that holds such a number or name. It is
  compared whole, so `n > 5` made `n >= 5` is refused, and so is `low=3` made `high=3`.

A 0 or a 1 that is only added or only removed outside such an expression passes, and so does a name or an expression with no
other number that is only removed.

Some sound changes are refused too: a number or a name that moves to another function, a comparison with a renamed or an
inlined variable beside a limit, a new name with a value of its own. Have a person review those. "What it does not see", below,
lists what the filter lets through.

## What is owed

The command starts no held suite. `owed: suite <name>` names each one whose guard covers a touched file, and
`owed: timing` a change of the kind that should also be timed, with `--time`. `owed: legs: 3 more reach <path>` counts the
legs that use a touched check and are no part of the proof; your merge bar runs them. A proven commit still owes all of these.

## What it does not see

- Work done by a child process that is not Python. The line says how many it could not follow, at least.
- A changed line in a shell or JavaScript file. Only Python lines are recorded, so such a commit reads `unproven`.
- A file written outside the copy, the temp directory included, and what a command adds to `.git/objects`. Of git's own
  files, the logs are not compared, and the index only by its entries.
- A file's time or mode, an empty folder, and what stands inside a repository the command made.
- The figure of a clock. A printed duration that differed between runs of the old code is not compared, and any other is.
- A check that runs its changed lines and then fails for another reason. That failure counts as the planted red.
- In a check, the filter on constants lets these through, and then only the runs can show a difference:
  - a text, a truth value or a pattern inside a function or outside any assignment, where no expression compared whole holds it;
  - an expression or a name that is only removed, and a 0 or a 1 that is only added or only removed outside such an expression;
  - another function called in place of one, another exception or other name of Python's own, and an operation that holds only
    calls and local names;
  - a local name exchanged for another where no number, outside name or attribute stands in the same expression, and with it
    which local name, parameter or argument a number is given to;
  - the statements around an expression: a branch turned round, a return that comes earlier;
  - what a star import brings, and a limit that is read when the check runs.
- A check that no other names in full: one named in parts, by `python -m`, or only in a data file. It is graded as ordinary
  code, and so is one that a self-test alone runs.
- A removed function that nothing names but a framework calls by itself, or one whose name another language puts together.
- An input nobody tried. It alters files the command read, a few of them, and no argument or environment variable.
- How the change behaves on another machine or operating system.

A command that commits, or that prints a time only on an altered input, can read as changed although it behaves the same.
