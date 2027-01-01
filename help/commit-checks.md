# The commit checks

**What it is.** A few cheap checks that once ran only at the push boundary now run in the pre-commit
hook, at the commit that would break them. Each runs only when the staged set selects it, reads only
what the commit stages, and refuses the commit with a line naming what to fix. A fix made there is
one edit; the same fix found at the push can need a history rewrite or an owner grant.

Two more rules are asked by the `commit-msg` hook, and again at a merge and at the push:
[a product commit names a specced unit](#a-product-commit-names-a-specced-unit), and
[a build's work is committed under a live run](#work-with-no-run). A third is asked by that hook and again by the
merge bar: [a unit's commit holds its brief row](#a-units-commit-holds-its-brief-row).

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
one exception, and it is held to its own limits. The `routed commits name a specced unit` leg asks this of every
commit that has not landed. The hooks ask the same rules three times before that. A bad commit that
[landed anyway](#a-commit-that-landed-anyway) is filed once and blocks nobody.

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
| a listed commit cannot be read | the same line with exit 2, and the work goes on | refused in the same words, with exit 3: rewrite the commit that the output names, or repair the clone |

Both refuse the push because a published commit is not listed again, and one that cannot be read leaves the others
of that push ungraded.

### What only the push catches

- `git commit --amend` where only the message changes, such as one that drops the unit id. Git tells no hook that
  a commit is an amend, so the check reads it as a new commit on `HEAD`.
- An amend that adds product code to the commit that holds the unit's spec.
- An amend that grows a red fix past a limit.
- A new commit on top of a merge that repeats the merge's own subject. It reads as an amend of that merge.
- A fast-forward merge, a rebase, a cherry-pick, a revert and `git am`, which run no `commit-msg` hook.
- A message typed in an editor with no blank line above git's own comment lines, where one of those names a unit.
- A commit or a merge where the check could not run.

A commit pushed with `--no-verify` is found by the next merge of its branch, and by the leg until it lands.

### Where it refuses more than it should

- **An amend of a merge that changes its subject.** `git commit --amend --no-edit` over a repaired merge passes, with one
  line that says why. With another subject it reads as a new commit that names no unit. Run
  `git commit --amend --no-edit` with the repair staged first, then `git commit --amend` for the message alone.
- **A fork.** What has landed is the default branch of one remote. A merge of `upstream/main` into a fork that tracks
  `origin` is graded for each commit that `origin/main` does not hold, and nobody in the fork can change one.
  `GOV_REMOTE=upstream` on that one merge lets it through. The leg refuses the same commits at the landing, and
  there the push's own range names them, so landing them takes the owner's override. No setting names a second
  landed branch.
- **A local default branch that is behind**, in a clone with no ref for the remote's. A merge can then be refused for a
  commit that landed. The commands above end that.
- **WSL's bash over a Windows checkout.** Every commit is refused there, with a line that names the shell to use.

What it does not check: whether the unit's scope covers the change, and what a merge itself changes, such as a
conflict resolution that adds product code.

## A commit that landed anyway

A push with `--no-verify`, or the owner's override, can land a commit that breaks a rule. Nobody can change it any
more, so it blocks no later work. The `routed commits name a specced unit` leg refuses only what has not landed:
the pushed range at a push to the default branch, and otherwise what your branch holds past
[what counts as landed](#what-counts-as-landed). It prints the landed ones beside that, and they never fail it:

```text
routed-commits: UNLANDED past refs/remotes/origin/main 9c0d1e2f · graded 3 · 0 exempt by the 2026-10-09 cutoff · 1 merge(s) · 4 not routed · …
routed-commits: LANDED on refs/remotes/origin/main 5e6f7a8b..9c0d1e2f · graded 41 · … · 1 not filed · 30 row(s) in memory/project/routed-debt.txt
routed-commits: LANDED — on refs/remotes/origin/main and against a rule. It blocks nothing, and a later landing files it:
  1a2b3c4d fix: a — no unit id — names no unit
```

The next landing files it in `memory/project/routed-debt.txt`, and from then on it is only counted. You do nothing:
the lander's `regen.py --write` writes the file and commits it. Where remote CI grades each push, as this repository's
does, it refuses such a commit in the run of the push that brought it in and in no later one.

### What a row means

```text
judged-through	<sha>
<sha>	<landing sha>	names no unit
```

| Line | What it says |
|---|---|
| `judged-through` | the landed commit up to which the history was judged; each landing moves it |
| any other | one commit: its sha, the merge or commit that brought it onto the default branch, and the rule it breaks |

A row is a record and excuses nothing: no check reads it to let a commit through. A landed commit is judged once,
so a rule that changes later, or a spec that moves, adds no row and takes none away. Do not edit the file.
`python tools/memory-tree/routed_commits.py --debt-check` refuses a line that is no landed violation, and prints the
command that repairs it, after a merge where your branch and the default branch merged each other (below):

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```bash
python tools/memory-tree/routed_commits.py --debt-write
```

Both verbs, and `regen.py` with them, stop with exit 2 in a shallow clone, where the history is cut short. The first
write in a repository judges its whole landed history from `ROUTED_COMMIT_CUTOFF`. If that outlives
`GATE_REGEN_BOUND`, run the command by hand once and commit the file.

### A repository with no remote

The local default branch counts as landed there. So a bad commit made directly on it is filed and never refused,
and one on a branch beside it is refused until it is merged.

Where a remote exists and your clone cannot read its default branch, the local one stands in for the leg, the output
names `refs/heads/<branch>`, and one more line gives the command that ends it. Until you run it both verbs leave
the file as it is.

### A branch and the default branch that merged each other

Such a history has landed up to two commits and not one, and neither holds the other. The leg counts what either of
them holds as landed, and names both. `--debt-write` then says `nothing written` and leaves the file as it is, and the
next landing with one such commit files the rows.

So the write alone does not repair a file that `--debt-check` refuses there. The check names the step that comes
first: merge the default branch into yours, and commit that merge. Its tip is then the one commit up to which your
history has landed, and the write repairs the file. With the remote `origin` and the default branch `main`:

<!-- run: no — merges a branch and runs a kit by its path in gov's checkout, both absent from a scratch adopter -->
```bash
git merge refs/remotes/origin/main
python tools/memory-tree/routed_commits.py --debt-write
```

### What is no longer caught

- A landed commit that only a later rule, a later product path or a moved spec would refuse.
- A verdict that was wrong when it was filed. The row stays, and costs nobody anything.
- A row deleted by hand, or a mark moved on by hand, once that landed without the lander.
- A bad commit on the remote's default branch that your clone has not fetched.
- A bad commit made directly on the default branch of a repository with no remote: it is recorded, not refused.
- A bad commit that remote CI did not see, after a cancelled run or where no such workflow runs. It is still printed
  and filed.

A row can name a later landing than the true one, where several pushes went by without the lander.

## What the opening of a build may write

The first `--preflight` of a build looks at what its branch changed. Everything in the build's own folder is yours to
write. Outside it, an opening writes only what follows from that folder:

| Path | What may change |
|---|---|
| `memory/project/readme-contract.txt` | one new row, this build's own, as the index generator writes it |
| a generated index, such as `memory/LIVE.md`, the ledger and the backlog shards | the bytes that the generator of the default branch gives |
| the README of a build that exists already, such as a parent | the same |
| `.claude/hook-packs.json` and `.claude/settings.json` | the bytes that `settings-merge.py` of the default branch gives |

Anything else is refused, and nothing is written. The lines before the refusal say how much the branch carries and
what it was measured against:

```text
unattended: preflight — the branch carries 14 changed path(s), 6 of them outside memory/builds/aFoo/
unattended: preflight — the opening is measured against the tip the remote advertises, bafb40d4
UNATTENDED check 114 FAILED — a first preflight found this branch carrying a change that opening a build does not write, … 1a2b3c4d memory/LIVE.md: its bytes are not the ones the renderers of the default branch give: …
```

**How to answer it.** The refusal ends with the newest commit that touches the first such path, the path and the
reason. For a generated file, undo the hand edit and render again. For anything else, take the build to a fresh
worktree with the commands it prints. Their base is the commit that was measured, so they leave a stranger's commit
behind.

**What it is measured against.** Where `LANDER_MODE` in `.unattended.conf` is `in-place`, the tip that the remote
advertises. A commit that only your local default branch holds is a stranger there, since the run's own branch is what
lands. Where the remote gives no tip, the local default branch stands in, and the line says so. Where the mode is
`primary` or not declared, a run lands through the local default branch. What that branch holds is no stranger then,
and a generated index passes by its path and not by its bytes.

**What it costs.** The bytes come from a render over the default branch, in a scratch copy of the repository. That
takes a minute or two, and more on a busy machine. A later preflight of the same run does not ask again.

**What it does not check.**

- An index that the opening should have moved and did not. The bar's own check refuses that one.
- The bytes of an index where the run-gates kit or python is missing. It passes by its path, and a `NOTE` names it.
- Work that a session with a shell hides by rewriting its branch. This is a guard against accident.

## Work with no run

A build is worked on under a run, whose record is `RUN.md` in the build's folder. A commit that does a build's work
while the build has no live run is refused, because nothing would hold that work to being finished. The rule covers
builds opened on or after `RUN_RECORD_CUTOFF` in `.unattended.conf`. Where the key is blank or absent, nothing is asked.

A commit belongs to each build whose folder it touches, and to each build whose unit id stands in its subject or in
a `Pass:` trailer. For such a build with no live run, two things are refused:

- a new file under `spec/`, `build/` or `reviews/` of its folder;
- a path outside every build folder that [opening the build may not write](#what-the-opening-of-a-build-may-write),
  such as a product file. A generated index passes here by its name, and preflight reads its bytes.

```text
UNATTENDED check 123 FAILED — this commit does the work of a build that has no live run, so nothing holds that work to being finished; open the run first with --open-build <slug> --keepalive-id <id>, then commit again - the build, its run, the first path and why: aFoo, none, memory/builds/aFoo/spec/2027-01-04-spec-TOOL-aFoo-1.md: a new file under spec/
```

**How to answer it.** [Open the run](open-build.md), then commit again. The word after the slug says what was found:

| The run | It means |
|---|---|
| `none` | the build has no `RUN.md` |
| `finished` | the record reads `LANDED` or `ABORTED`, or carries `abandoned`; or it reads `LANDING`, or `HELD` for an owner to land, and the default branch holds it as it stands |

The same command opens a build for the first time and reopens a landed one. So a revert of a landed build, or a fix to
it, needs a run too. An opening that already holds a file under those three folders is refused as well: open the build
first, then add it. A `Red-fix:` commit is not asked, and keeps [its own limits](red-fix-lane.md).

**What still commits with no run.** The opening of a build and its repair, a change to a record that exists already,
an ask filed in a `BACKLOG.md`, the taking back of a stray change, so that its file reads again as it does where the
branch left the default branch, or the README registry as it does there with this build's row added, a commit that touches no build and names no unit, and the commit that ends a run together
with that run's own record.

Undoing what has landed is no taking back. Under a `LANDER_MODE` other than `in-place` that holds for what landed on your
local default branch and is not pushed yet, so a commit must read as it does where the branch left both. A stray change to a
file that such unpushed work changed too is therefore refused: take it back first, in a commit that names no unit and touches no build.

**At a merge.** Only a merge of the default branch into another branch is asked, and only about what the merge itself
wrote: a path that neither side holds as it is, and that git's own merge of the two would not give. What the default
branch gained is never taken for your work, nor is a file that both sides changed in different places.

**At the push.** The `pre-push` hook hands every commit that the push publishes for the first time to
`unattended.sh --check-pushed`, which asks the same of each by its own tree, so one made with `--no-verify` is found
there. <!-- usage: verb:unattended.sh:--check-pushed 9592ff2e --> Work done while a run was live stays good once the
run has ended:

```text
UNATTENDED check 123 FAILED — … 1a2b3c4d: aFoo, none, memory/builds/aFoo/spec/2027-01-04-spec-TOOL-aFoo-1.md: a new file under spec/
unattended: --check-pushed — a commit already made is not repaired in place: cut a branch from what has landed, 9c0d1e2f, open the run there with --open-build, then git cherry-pick the commits onto it
pre-push: REFUSING — this push would publish a commit that does the work of a build while no run of it was live. …
```

**What it costs.** A commit that touches no build lists the staged paths and starts nothing else. One of a build past the
date starts the driver, a few seconds, and more on a busy machine.

**When it cannot run.** A missing kit or python, or an answer git does not give, is one line, and the commit or the push
goes on. A cutoff that is no date is named, and the driver then refuses every call until it is repaired.

A clone that does not know the remote's default branch cannot tell whether a closed run has landed, or whose work a
merge brings in. It says so, takes the run for a live one, and names the repair:

```text
unattended: NOTE - whether the run of aFoo has landed was not asked, and it was taken for a live one, because this clone does not know the remote's default branch: git remote set-head origin --auto, or export GOV_DEFAULT_BRANCH=<branch>
```

**What it does not check.** Whether the live run covers the work, or whose session holds it. What the default branch holds
is read as last fetched. A session that blanks the key, writes a `RUN.md` by hand or skips both hooks passes: this
is a guard against accident.

## A unit's commit holds its brief row

A run hands each builder a written brief, and notes it in the run record, `RUN.md`, as a brief row: the file's path and
the first twelve digits of its hash. The merge bar reads that row in the commit that built the unit, and nobody can add
it there later. So the `commit-msg` hook asks for it while the commit can still be changed. What the merge bar does with
a row that came late is [below](#a-brief-row-that-came-late).

**When it runs.** On a commit whose `Pass:` trailer names a unit of the run on this branch. The build must have opened on
or after `BRIEF_RECORDED_CUTOFF` in `.unattended.conf`, and its run must not have ended. Otherwise nothing is asked.

**What it refuses.** The unit's last brief row in the `RUN.md` that the commit holds must name a file the commit holds,
at the hash it has there:

```text
UNATTENDED check 49 FAILED — --check-commit: this commit may not be the pass of the unit its Pass: trailer names: TOOL-aFoo-1, which has no usable brief row in this commit, … brief-row: unusable · TOOL-aFoo-1 · no-row · memory/builds/aFoo/RUN.md holds no brief row for it in the index
```

**How to answer it.** The word after the unit says what was found, and the refusal prints the commands:

| The word | What was found | The repair |
|---|---|---|
| `left-out` | the brief row is in your `RUN.md` and not in this commit | stage `RUN.md` by name, and commit again without naming paths |
| `no-row` | no brief row for the unit | run `--brief`, stage `RUN.md` and the brief, and commit again without naming paths |
| `bad-hash` | the row's hash is not twelve hex digits | run `--brief`, stage `RUN.md` and the brief, and commit again without naming paths |
| `no-file` | the commit holds no file at the row's path | stage the brief, run `--brief`, stage `RUN.md`, and commit again without naming paths |
| `moved` | the brief changed after its row was written, or its edit is not staged | stage the brief, run `--brief`, stage `RUN.md`, and commit again without naming paths |

`git commit -- <path>` commits only the paths it names. A staged `RUN.md` stays behind then, which is how most rows are
left out.

**When it cannot run.** The commit goes through, and one line says that the brief row was not checked:

```text
unattended: --check-commit could not check TOOL-aFoo-1's brief row, so nothing says it is recorded: brief-row: did not run · …
```

**What it does not check.** A commit made with `--no-verify`, or in a clone with no `commit-msg` hook; the bar still grades
both. A commit in a parallel pass's own worktree, whose branch no run names. Whether the brief is any good.

### A brief row that came late

The `brief-recorded` check of the merge bar reads every closed unit's brief row again. Before it refuses a unit, it asks
what the history already answers:

| What happened | What the check does |
|---|---|
| The row was **late**: written by the time of the build commit, and committed after it | accepts the unit, if the brief in the build commit matches the row |
| The commit taken for the build commit was a records commit | reads the unit at its own `Pass:` commit instead, unless an earlier commit built the unit with no `Pass:` line for it |
| The row is **missing**, or was written after the build commit, or the brief had changed | refuses the unit |

Nothing is owed for an accepted unit. Its name is on a line of the check's output:

```text
brief-recorded: SETTLED BY A LATE ROW — written by the build commit and committed after it: TOOL-aFoo-1
```

A late row is no repair for a missing one: a row that `--brief` writes today carries today's time, so it settles nothing that
was built before.

**A stale row in the exception list.** `memory/project/brief-recorded-waiver.txt` names the units whose missing row was
excused. Where a listed unit is accepted, its row is stale and the check refuses it by name. Delete that row from the list
and commit; nothing else is owed. The first run after the kit update can name several at once.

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
