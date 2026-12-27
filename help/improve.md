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

## The verdicts

| Verdict | What it means | What to do |
|---|---|---|
| `proven-smaller` | fewer lines of code, same behaviour | run what the line says is owed, then land it |
| `proven-less-work` | fewer processes started or files opened, same behaviour | the same |
| `proven-faster` | faster in five alternating pairs, same behaviour | the same; the time holds for your machine |
| `no-gain` | behaviour is the same, and nothing is better or a count is higher | drop the commit, or say what else it is for |
| `unproven` | a part of the proof is missing, and the line names it | add a command that reaches the line, or have a person review it |
| `behaviour-changed` | the same input gives another exit, output or left file, and the line shows the first difference | fix the commit, or land it as a change of behaviour |
| `does-not-apply` | the commit is empty, or edits a test, fixture, waiver, limit, manifest or this tool | split the commit: what judges a change cannot be part of it |

The three proven verdicts combine, as in `proven-less-work + proven-smaller`.

## Gate files

The line says `gate` when the commit touches a check: a script a leg of `gate-legs.json` runs, a git hook, a
`check-*` file. A check that never fails proves nothing, so its commit owes one thing more: an altered input on which the
old check fails and the new one fails in the same way. The command looks for one itself. `no planted red for <path>`
means it found none, and the commit reads `unproven`.

## What is owed

The command starts no held suite. `owed: suite <name>` names each one whose guard covers a touched file, and
`owed: timing` a change of the kind that should also be timed, with `--time`. A proven commit still owes them.

## What it does not see

- Work done by a child process that is not Python. The line says how many it could not follow, at least.
- A changed line in a shell or JavaScript file. Only Python lines are recorded, so such a commit reads `unproven`.
- An input nobody tried. It alters files the command read, a few of them, and no argument or environment variable.
- How the change behaves on another machine or operating system.
