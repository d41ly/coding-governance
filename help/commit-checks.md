# The commit checks

**What it is.** A few cheap checks that once ran only at the push boundary now run in the pre-commit
hook, at the commit that would break them. Each runs only when the staged set selects it, reads only
what the commit stages, and refuses the commit with a line naming what to fix. A fix made there is
one edit; the same fix found at the push can need a history rewrite or an owner grant.

One more rule is asked by the `commit-msg` hook, and again at a merge and at the push:
[a product commit names a specced unit](#a-product-commit-names-a-specced-unit).

## How a refusal reads

Every check runs before the hook refuses, and the last thing it prints is one numbered list of every
fault found, so the end of the output is enough to fix them all and commit once:

```text
pre-commit: REFUSED — 2 fault(s). Every check ran, so this is the whole list; fix them all, then commit once:
  1. FAIL test_dossier_holds_no_prose · memory/map/features/x.md:12 holds prose
  2. ratchet refused; its own lines are above
```

An entry is a check's own refusal line with up to three lines after it, cut at 300 characters. A check
that prints no such line is listed by its name. Under a stale map or index stands the reason it
was not rendered into the commit ([the commit render](commit-render.md)). The `commit-msg` hook runs only
after this one passes, so its refusals are not in the list.

Every check reads what the commit holds, under `git commit -a` and `git commit -- <path>` too.

## A product commit names a specced unit

A commit that changes a product path, one under `ROUTED_PATHS` in `.memory-tree.conf`, names a unit id in its
subject or in a `Pass:` trailer, and an earlier commit holds that unit's spec. A [red fix](red-fix-lane.md) is the
one exception, and it is held to its own limits. The `routed commits name a specced unit` leg asks this at the
landing, when a commit can no longer be changed cheaply. The hooks ask the same rules three times before that.

### At the commit

The `commit-msg` hook refuses the commit, and says which rule it breaks and the way out:

```text
routed-commits FAILED — this commit changes a path under ROUTED_PATHS: no unit id — names no unit
routed-commits: the way out is a unit id in the subject or a `Pass:` trailer, whose spec an earlier commit holds. `python tools/memory-tree/gov_record.py new spec <ID> --tier 1` writes a micro-spec
```

| The line ends | What it means |
|---|---|
| `names no unit` | no unit id, and no `Red-fix:` trailer that counts |
| `no spec defines it at HEAD` | the id is mistyped, or its spec is not committed or staged |
| `no spec at its first parent <sha8>: <path>` | the spec is staged in this same commit; commit it first, alone |

A commit that changes no product path prints nothing, and neither does any commit where the conf names no product
path or no `ROUTED_COMMIT_CUTOFF`.

### At a merge

The same hook grades the commits that a merge brings in and that have not landed, so a bad one made with
`--no-verify` is found while its branch can still be changed:

```text
routed-commits: merge · 3 commit(s) not on refs/remotes/origin/main
routed-commits FAILED — a commit that is not on refs/remotes/origin/main breaks a rule:
  1a2b3c4d fix: four files — no unit id — names no unit
routed-commits: this merge was not made. Leave it with `git merge --abort`, change the commit on its branch, and merge again
```

A merge of the default branch brings in only what landed, and is never refused for it. The lander's `--prepare`
makes a merge too, and [says so](landing.md#what-the-other-lines-mean) when the hook refuses it.

### At the push

The `pre-push` hook grades every commit that the push publishes for the first time and that has not landed, on
every branch and before any bar. It prints the same list, and refuses:

```text
pre-push: REFUSING — this push would publish a commit that breaks a rule of routed_commits.py. It is named above and can still be changed (TOOL-aLapsedWaiver-2).
```

Change the commit with `git rebase`, and push again.

### What counts as landed

The default branch of the remote, as your clone last fetched it. A push asks the remote it goes to. A merge asks the
one that `GOV_REMOTE` names, else the branch's own remote, else the only one. `GOV_DEFAULT_BRANCH` can name another
branch. Each line of output names the ref that was read.

Where your clone holds no ref for that branch, the local default branch answers, and the line says why and which
command ends it:

| Why | What to run |
|---|---|
| your clone does not know the remote's default branch | `git fetch <remote> '+refs/heads/*:refs/remotes/<remote>/*'`, then `git remote set-head <remote> -a` |
| your clone holds no ref for the named branch | `git remote set-branches --add <remote> <branch>`, then `git fetch <remote>` |
| several remotes and none chosen, or a name that is no remote | `export GOV_REMOTE=<remote>` |
| no remote and no such local branch | `export GOV_DEFAULT_BRANCH=<branch>` |

So the first push to a new, empty remote is not refused for old commits that your local default branch holds. The hook
prints how many it left out. Where there is no local default branch either, a merge goes on with one line, and a
push grades every commit it lists.

### When the check cannot run

| What happened | At a commit or a merge | At a push |
|---|---|---|
| the kit or python is missing, or the check says that it cannot answer | one line, `the routed-commits check did NOT run`, and the work goes on | the same |
| the check crashes | the same line with the exit | refused, `the routed-commits check could not judge <sha8> (exit <n>)`: repair the memory-tree kit and push again |

A crash refuses the push because a published commit is not listed again.

### What only the push catches

- `git commit --amend` where only the message changes, such as one that drops the unit id. Git tells no hook that
  a commit is an amend, so the check reads it as a new commit on `HEAD`.
- An amend that adds product code to the commit that holds the unit's spec.
- An amend that grows a red fix past a limit.
- A fast-forward merge, a rebase, a cherry-pick, a revert and `git am`, which run no `commit-msg` hook.
- A message typed in an editor with no blank line above git's own comment lines, where one of those names a unit.
- A commit or a merge where the check could not run.

A commit pushed with `--no-verify` is found by the next merge of its branch, and in the end by the leg.

### Where it refuses more than it should

- **A fork.** What has landed is the default branch of one remote. A merge of `upstream/main` into a fork that tracks
  `origin` is graded for each commit that `origin/main` does not hold, and nobody in the fork can change one.
  `GOV_REMOTE=upstream` on that one merge lets it through.
- **A local default branch that is behind**, in a clone with no ref for the remote's. A merge can then be refused for a
  commit that landed. The commands above end that.
- **WSL's bash over a Windows checkout.** Every commit is refused there, with a line that names the shell to use.

What it does not check: whether the unit's scope covers the change, and what a merge itself changes, such as a
conflict resolution that adds product code.

## A date-cutoffs row's value

`memory/project/date-cutoffs.txt` holds one row per `*_CUTOFF` key of a root conf. Its value column
is the cutoff date as eight digits, `YYYYMMDD`, and `99991231` for a blank cutoff.

**When it runs.** On a commit that stages a path whose last segment is `date-cutoffs.txt`, the hook
runs the memory-tree kit's `ratchet.py cutoff-dates --staged`. A commit staging no such path starts
no python.

**What it refuses.** The check reads the cutoff home from the index, not the working tree, and
prints one line per bad row, its conf and key joined by a TAB, then the commit is refused:

```text
cutoff-dates · memory/project/date-cutoffs.txt · .memory-tree.conf DEVIATION_BUILDS_CUTOFF · 1 is not a YYYYMMDD calendar day
cutoff-dates · memory/project/date-cutoffs.txt · 41 rows
```

A value is refused when it is not exactly eight digits or does not name a real calendar day: `1`,
`2026121`, `020261214` and `20260230` are refused, `20260102` and `99991231` pass. The value is
graded as the row spells it, so `020261214` is refused even though its number reads as a day. A row
the ledger parser cannot read is refused too, with its line number.

**When it cannot run.** Exit 2 is nothing measured: a git read that failed, a registration the
ledger refuses, or a usage refusal. The hook lets the commit through and prints one line, and the bar
still grades the rows:

```text
pre-commit: cutoff-dates leg could not run (exit 2); the bar still grades it
```

**How to answer it.** Set the row's value to the cutoff's date in its conf, as eight digits, stage
the file and commit again. The seed `ratchet.py measure-cutoffs` prints the measured row for every
cutoff key, whether its conf line is indented, carries an `export ` prefix or spells its key in any
case, as bash reads it.

**What it does not check.**

- That the date is the conf's date. `ratchet (both ways)` grades that at the bar.
- A conf's own `*_CUTOFF` value.
- A cutoff ledger stored under another file name. The hook does not select it, though the check
  grades it when run, and the bar still grades it.

## The names a build instrument adds

A program saved under a build's `build/` folder, a replay or a probe kept at the bytes that ran, is
graded by the lexicon like product code. The bar's `lexicon naming predicates` leg counts its
offenders; this check refuses a new one at the commit that adds it.

**When it runs.** On a commit that stages an added or modified `.py` or `.sh` file under
`memory/builds/*/build/`, the hook runs the lexicon kit's `lexicon.py --staged -- <path>...` over
exactly those paths. A commit staging no such path starts no python.

**What it refuses.** For each path, the check reads the functions and types the staged copy holds
that the committed copy does not, and grades each by the bar's two predicates: a function whose
leading word is not in the declared verb table, and a type whose name ends with a banned suffix such
as `Manager`. Each offender prints one line naming the path, line, name and, where the canon knows
it, the rename it owes, then the commit is refused:

```text
lexicon: staged · memory/builds/dX/build/replay.py:<line> · commits · leading token 'commits' is not in the declared VERBS table — UNRULED: no canon cluster holds 'commits', so this is a scoping question and not a rename
lexicon: staged · 1 path(s) · 6 definition(s) added · 5 offender(s)
```

A name already in the committed copy is not graded again, so an edit to an instrument that holds
old offenders passes. A file moved with `git mv` is compared with its source, so a move adds nothing.
The kit's verb and suffix waiver files waive here as they do at the bar.

**When it cannot run.** Exit 2 is a git read that failed or a usage refusal, so nothing was measured.
The hook lets the commit through and prints one line, and the bar's `lexicon naming predicates` leg
still grades the names:

```text
pre-commit: lexicon staged leg could not run (exit 2); the bar still grades it
```

**How to answer it.** Rename the function so it leads with a verb the table declares (the line names
the rename when the canon holds one), or the type so it ends with no banned suffix, stage it and
commit again. Where the instrument must stay at the bytes
that ran, `git commit --no-verify` keeps it, and the bar's pin still counts its offenders.

**What it does not check.**

- A `.js` instrument, or any file outside `memory/builds/*/build/`.
- The naming-convention and vocabulary cells, the pin's count, and a name the commit removes.
- A file whose staged copy does not parse: it reads as holding no definition, and the bar grades it.
- A name git quotes because it holds non-ASCII characters: the hook selects by the unquoted spelling.
