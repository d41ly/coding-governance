# Parallel passes

**What it is.** An unattended build runs its units in passes, and two passes may be open at once. Before
a pass starts, the main loop declares the paths it will write with `--dispatch`. This page says how
a run picks two units to build at once, and what happens to a path a pass turns out to need and nobody
declared for it.

## How a run starts two units

`unattended.sh --plan <slug> --paths` prints one `start:` line for a build with a live run. It names the
units that may start now, at most two in flight:

| Line | What the run does |
|---|---|
| `start: A B · in flight: none` | starts both, each in a worktree of its own |
| `start: A · in flight: B` | starts A in a worktree of its own, beside B |
| `start: A · in flight: none` | starts A, in a worktree or in the run's own tree. Beside a pass in the run's own tree nothing else starts, because a merge needs that tree clean |
| `start: none · in flight: A B` | waits for a return, where a call for A or B is running in this session |
| `start: none · in flight: none` | reads `next:`, which says what is owed |
| `start: none · unreadable: <why>` | goes on one unit at a time by `next:` |

`held:` at the end of the line names the first ready unit that was kept out, and why:

| Reason | Meaning |
|---|---|
| `after A` | A stands earlier in the build order and has not been dispatched |
| `consumes A` | the unit's spec consumes from A, which is not finished |
| `declares no path` | the spec names no file, so nothing shows that the two are apart |
| `A declares no path` | the same, of the unit it would start beside |
| `shares <path> with A` | both specs name that file, or one names a directory that holds it |
| `<path> is the generator of <index>, which A declares` | one unit would change a generator while the other renders its output |

For each unit in a worktree of its own the run calls `--dispatch` and `--brief`, makes one records commit,
and then calls the unit harness with that commit as `passBase` and the declared paths as `writes`. Each
pass comes back through `pass-tree.sh --merge` when it returns, or is taken away with `--remove`. Then
the run reads the line again.

That records commit is one of the two commits a unit takes, apart from its fix passes. The other is its pass
commit. The records commit, `Pass: none`, holds the fold and the CLOSED status of each unit finished before
it, and the spec, the INPROGRESS status, the dispatch row, the brief row and the prompt files of each unit
it starts. It is made while no pass is being built in the run's own tree, and before the next
`pass-tree.sh --merge`, which wants a clean tree. Five cases stand beside the two commits:

- A pass in a worktree of its own also gets the merge commit `pass-tree.sh --merge` makes.
- Where a spec audit is declared, the build harness commits the specs itself, because the audit reads them
  at `HEAD`. Where none is, the run passes `commitSpecs: false`, and the specs ride the records commit.
- Two units started together share one records commit. Each is folded and closed in the next one.
- The last unit's fold and status ride the build's closing records commit, which lands before `--close`.
- A unit that landed code already satisfies takes one commit and no pass. See
  [A unit with nothing left to build](#a-unit-with-nothing-left-to-build).

The first `--dispatch` of a build also writes the build's route on the orientation card, which the write
gate reads. It does that once for each build, where the session's card does not route it yet. If the route
cannot be written, the dispatch still stands and one line says why. No append by hand is needed for a later
unit, because the gate admits it by its dispatch row. A spawn whose marker names an `item=` tag still needs
its unit on the card. An attended build has no run-state file, so it still appends for each unit.

**In flight** means dispatched with no pass commit on the run's branch yet. A pass that died, or came back
with no commit, still counts, and so does one that committed on its own branch and was never merged. So the
run waits only for a unit with a running call in this session. For any other unit in flight, a resumed
run's included, it looks at the unit's pass branch first:

| The pass branch | What the run does |
|---|---|
| holds a commit | brings it back with `pass-tree.sh --merge`, then starts its pass legs in the background with `pass-legs.sh --base <its fork point> --at <that commit>`, since no return carries them |
| holds none | takes it away with `pass-tree.sh --remove`, then dispatches the unit again or defers it with `--rescope --act defer` |
| does not exist, because the pass was built in the run's own tree or never started | reads that tree and settles what it left, then dispatches the unit again or defers it with `--rescope --act defer` |

A pass commit can also be on the run's branch already with no check behind it, one built in the run's own
tree included. Where this session cannot show a verdict for it, because its check was never started or left
none, the run starts its pass legs with
`pass-legs.sh --base <the commit the pass started from> --at <the pass commit>`, before any unit that
consumes from it or shares a declared file with it. [The pass legs](pass-legs.md) says what that check runs.

A pass does not declare the build's own README, even where its spec names it. It changes that file only
inside the generated regions, which need no declaration.

The line names and does not decide. `--dispatch` still refuses what it refused before. The line cannot see
a check that still runs over a finished pass, so a unit that depends on that pass waits for the verdict.

**A supervised build** reads `next:` and launches one unit at a time. It passes over the `start:` line. An
attended build has no run-state file, so it gets no such line.

## When a unit's spec is written

A build does not write every spec before its first line of code, because the later ones would go stale. A
unit's spec is written once the unit is due: each of its parents is finished or being built. Until then the
unit is one row of scope in the authored table of the build's README, between the `roster:units` markers:

```
| Order | Unit | Parents | Scope |
|---|---|---|---|
| 3 | TOOL-x-3 | TOOL-x-1 | the report reads the new field |
```

The build harness holds back a unit that is not due. A deferred unit does not hold back a unit whose parents
come from the order. Three optional arguments tell the harness what is due:

| Argument | What to pass |
|---|---|
| `inFlight` | the ids after `in flight:` on the `start:` line. In an attended build, the units whose spec reads INPROGRESS |
| `deferred` | the ids whose status column in `--plan` reads DEFERRED. A unit that names one in its `Parents` cell still waits |
| `units[].parents` | the ids in the unit's `Parents` cell. Left out, every unit of a lower order is a parent. An empty list makes the unit due at once |

What the harness returns names each unit it held in `later`, with the units it waits for. Call the harness
again, fresh, once a unit is dispatched or finished and nothing is being built in the run's own tree. In a
build that declares a spec audit, that call also passes `round`, the next round no call has used, and
`auditIds`, the due units that get their specs in it. Until then `next:` can show a held unit as
`(MISSING - spec it first)`. That is no reason to stop: go on with what `start:` names. A held
unit is not forgotten, because a run cannot close while a planned unit has no spec.

## A unit with nothing left to build

Not every unit is built by a pass. Code that lands while a build runs can satisfy a later unit's spec, and
such a unit needs no dispatch, builder, worktree or merge. So before the run rewrites a spec or dispatches a
unit, one read-only agent compares every unit that is still open with one commit. It makes each criterion's
observation there, and the main loop makes those that need a gate. The result is one research record.

One comparison takes the whole remaining set. A later one reads again only the units that were corrected, or
whose named paths moved, since the last compared commit. With none of either, the earlier record stands. The
record gives each unit one of three sorts:

| Sort | What the run does |
|---|---|
| nothing left | closes the unit in a records commit of its own |
| small edit | corrects the spec, with a rev bump, and compares that unit again |
| real build | dispatches the unit as usual. A unit that fits neither other sort is one too |

The closing commit carries no `Pass:` trailer. It holds the unit's acceptance ledger, whose first lines name
who observed and at which commit, a deviation record for each name that changed, the spec's CLOSED status and
the rendered indexes. Every path in it is in the record surface: the build's folder, the shared records and
the generated indexes. A product path in it makes the unit a built one, and the brief check at the bar then
fails, because the unit has no brief.

Where the closing commit holds a deviation record, the same commit folds it: the spec's header moves one rev,
and its revision log gains a line that names the record. The record's `Hand-off` says who does that:

| `Hand-off` | What it says | Who folds it |
|---|---|---|
| `spec-to-code` | the spec still holds the old name | the spec writer, because the fold verb declines the record |
| `spec-revised`, with `Risk` editorial or additive | the spec's text already moved | `build_records.py fold` |

In a build opened on or after `DEVIATION_BUILDS_CUTOFF`, an unfolded `spec-to-code` record passes at the
commit and fails the `routed commits name a specced unit` leg at the closing bar and the push. No check names
an unfolded `spec-revised` one.
[Deviation records at the close](deviation-close.md#a-record-the-fold-never-reached) shows the line it prints.

The subject names that unit and no other. Neither form of the trailer works:

| Trailer | What happens |
|---|---|
| `Pass: <unit-id>` | the commit is refused, because the unit has no open dispatched pass |
| `Pass: none` | the commit goes through, and `next:` then offers the closed unit again as `READY - build it` |

The run closes a unit this way only where three things hold. Every unit its spec consumes from is CLOSED,
the unit has no open dispatch, and no path its spec names has moved since the compared commit. No check
reads the first or the last of these, nor who made the observations.

## What a pass may write

A pass may write the paths it declared, and any other path that nothing holds. A path is held by:

| Holder | What is held |
|---|---|
| A shared record | every path under `SHARED_RECORDS` in `.unattended.conf`, such as the decision log, for every pass |
| Another open pass | each path it declared, a file inside a directory it declared, and a directory holding one |
| A generated index another open pass declared | the script that generates the index |

A pass stops holding its paths once it has committed, once its unit's spec reads CLOSED or WONTDO, or
once its unit is deferred, until that unit is dispatched again, which needs its spec set back to
INPROGRESS first. CLOSED and WONTDO count for a unit dispatched again too. All of it is read as the pass
commit itself holds it, or for a pass built in a worktree of its own, where its merge joins the run's own
line. So a deferral staged into the pass commit counts, and a deferred unit dispatched again after that
write does not hold it. A shared record is always held. Generated outputs, the run-state file, the unit's
own brief and the unit's own deviation records need no declaration at all.

One function in the unattended kit's library, `check_path_held`, gives the answer in all three places
below, so a write that the commit admits is not counted against the run at its close. Where git ignores
letter case, as on Windows, `Tools/x.sh` and `tools/x.sh` are one path to it.

A declaration must use git's own spelling. `--dispatch` refuses a `--writes` path with a backslash, and one
that matches a tracked file or directory only when letter case is ignored, and it names the right spelling.

## What you see

**At the commit.** The `commit-msg` hook asks `--check-commit`. A path nothing holds goes through, and
one line names it:

```
unattended: --check-commit admitted path(s) TOOL-x-1 did not declare, held by no other open pass: src/b.py
```

A held path blocks the commit, and the message names the path and its holder. Take the path out of the
commit, or commit it after the holder has closed. No second `--dispatch` is needed for a path you may
write. Where git cannot list the staged paths the commit is blocked too, and committing again is the
remedy. Two refusals are separate and stay: a fix pass may not write the files of the check it is fixing,
and an amend of a pass commit may not add an undeclared path.

**At the merge of a pass built in a worktree of its own.** `pass-tree.sh --merge` asks the same question
before it merges, and prints one `REFUSING` line for a held path, with nothing written. It also refuses
an undeclared path that the run's branch changed since the pass's fork point, because both sides then
wrote the file unseen. Once the holder has closed, rebase the pass's branch on the run's branch and
merge again with the new fork point as `--from`. The rebase makes a new commit, so start the check of the
finished pass again too, with `--base <new fork point> --at <rebased commit>`, and disregard the verdict on
the old commit, red or green. Where git cannot list what either side changed, the merge is refused as well,
and running it again is the remedy.

**At the close.** Check 23 of the unattended leg reads each pass commit again:

| Line | Meaning |
|---|---|
| `SOLO` | no other pass was open beside it, so the write is reported and not counted |
| `UNHELD` | another pass was open and did not hold the path, so the write is reported and not counted |
| `FAILED` | the path was held as the commit landed, and the run is over `UNDECLARED_WRITE_BUDGET` |

A path shown with `(history could not be read)` counts as held, because git could not say. Run the check
again once git can read the repository. The answer is the same on the run's branch and on the merge that
`push-main.sh --prepare` makes of it.

This is where a commit made with `--no-verify`, which skips the hook, is caught.

## When two passes wait for each other

Two passes built side by side can each write a path the other declared, and then neither merges first.
Defer one unit with `--rescope --act defer`, which frees its paths. Merge the other, then set the first
one's spec back to INPROGRESS and dispatch it again: `--dispatch` refuses a unit whose spec reads DEFERRED,
because the write gate would deny its builder.

## What it does not check

- Whether the write was a good idea. A spec that missed a path still owes its deviation record.
- A file that one pass reads while another changes it. No verb sees that; the unit order is the guard.
- Whether two units that the `start:` line names depend on each other in a way neither spec declares. The
  pass legs, the merge and the closing bar meet such a pair.
- A commit marked `Pass: none`, which is taken at its word.
- A run whose base commit cannot be found. No holder can be placed in time there, so check 23 counts every
  undeclared write.
