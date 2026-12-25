# The red-fix lane

**What it is.** A product change needs a specced unit: the write gate refuses a write under a
product path with no buildable unit behind it, and the commit grader refuses a commit that names
none. The red-fix lane is the one exception. While a gate leg is recorded red, the fix for it may
be written and committed with no spec, and a typed record of the fix follows as the next commit.
Every other product write keeps its route through a specced unit.

The lane is three parts in two kits. The hooks kit's write gate, `scratch-guard.js`, admits the
write. The memory-tree kit's commit grader, `routed_commits.py`, admits the commit and holds it to
four limits. The same kit's `build_records.py` writes the record and joins every fix to its record.

## What opens the lane

A red row of the gate ledger. The ledger is `gate-ledger.tsv` under the worktree's own git dir,
and the bar runner and a [pass-leg run](pass-legs.md) both write it. The lane is open while it
holds an open red: a row whose status is `fail` or `timeout`, inside the bounds stated below.

The write gate asks the lane only when it is about to refuse a product write, and admits it when
all three hold:

- the switch below reads `on`, or no policy kit resolves beside the hook;
- the ledger holds an open red;
- the writer is the main loop, or a role agent whose role declares `writes = product`.

It then prints one witness line naming the open legs and what the commit owes:

```text
red-fix lane admits this write — open red leg(s): <leg>; its commit owes a `Red-fix: <leg>` trailer beside `Pass: none`
```

A red row is open only on this branch's present state. The runner carries forward every row a run
did not measure, so the gate bounds a row by the row's own head field, and counts it when all of
these hold:

- the row has the runner's nine-field form, which an older five-field row does not;
- its name is a leg of the manifest the conf key `LEG_MANIFEST` names, or, with the key blank, of
  `gate-legs.json` beside the installed run-gates kit; a blank key with no such file closes the
  lane;
- its head is `HEAD`, or an ancestor of `HEAD` that the landed revision does not reach.

So the lane stays open across the fix commit, and closes when a run records the leg green or the
branch lands. A leg a pass-leg run holds stays eligible: a full bar's red at `HEAD` opens the
lane. The gate itself writes nothing to the ledger. A spec write never reaches the lane. A broken
role index closes it, and so does a missing one where `.claude/agents/` still holds an agent file
the roles kit rendered; a missing index in a repository that never adopted the roles kit leaves the
lane open.

The lane also opens with no item in flight. While your session's card reads `item — none`, the
`actions.free` key refuses most writes and commits, and an open red admits the fix and its commit there
too, by the same three tests. Stage the fix in one call and commit it in the next. That check covers any
file of the tree outside the builds' records, such as a page or a test, where the write gate asks the
lane for product paths alone.
[The orientation card](orientation-card.md) says what else it admits.

## What the commit owes

A `Red-fix:` trailer naming the leg, one leg name per trailer line, in the final trailer block
beside `Pass: none`:

```text
fix(run-gates): the docs leg's stale anchor on the policy page

Red-fix: docs
Pass: none
```

The commit grader reads the trailer in place of a unit id. Each value must be a leg name of the leg
manifest in that commit's own tree. A value that names no leg, and a commit whose tree holds no
manifest, are violations that say so, and the grader's summary line counts the admitted commits as
`<n> red-fix`. A commit that names a unit as well is routed by its unit as ever, and its trailer is
still graded against the limits. An id that no spec defines, such as an ask's, is no unit: the commit is
graded by its trailer, and with no valid trailer it is refused as `no spec defines it at HEAD`.

The trailer is graded at the commit that writes it, too. Where a message holds a `Red-fix:` line,
the `commit-msg` hook runs `routed_commits.py --red-fix-message` over it, asking the push's question
of the message and the index. It grades the trailer's value only where the message names no unit that a spec defines and the
index or HEAD's own change writes a path under `ROUTED_PATHS`, and reads the manifest the index holds.
It looks for the spec in the folder of the build that the id names. Where it finds none it says so:

```text
routed-commits: red-fix message · names TOOL-dLinkedLibrary-109, which no spec defines, so its trailer is read
```

It grades [the limits](#the-limits) whether or not the message names a unit.
A value that names no leg, such as `Red-fix: docs (the stale anchor)`, is refused, and the commit is
not made:

```text
routed-commits FAILED — `Red-fix: docs (the stale anchor)` names no leg of tools/gate-legs.json at the index
```

Git does not tell the hook that a commit is a `git commit --amend`, so the check reads the paths
HEAD's own commit changed against its first parent beside the staged ones, every time. A message-only
`git commit --amend -m <text>` of a routed commit is graded, where the staged set alone holds nothing.
A fresh commit made over a routed HEAD is graded the same way, though the push would not grade it;
the remedy is a trailer naming a leg. A commit where neither writes a routed path prints:

```text
routed-commits: red-fix message · neither the index nor HEAD's own change writes a path under ROUTED_PATHS, so its trailer is not graded
```

The hook lets the commit through, and says so, where the kit or a python launcher is missing or the
verb cannot run; the push still grades the fix then. A message with no `Red-fix:` line starts no
python, and a merge's message is not graded at the commit.

The grader finds the manifest by the conf key `LEG_MANIFEST` of `.memory-tree.conf`. With the key
blank it falls back to `gate-legs.json` beside the run-gates kit installed beside the memory-tree
kit. Where no such kit resolves inside the repository, a lane commit is a violation that reads
`LEG_MANIFEST is blank`. The write gate takes the same fallback from the hooks kit, as the bounds
above state, so a default install opens both halves of the lane with the key left blank.

## The limits

Every commit carrying the trailer is graded against four limits, and a finding reds the grader.

| Limit | Bound |
|---|---|
| `L1 size` | at most 69 changed lines, added plus deleted, over all the product paths of the commit; a binary path is over |
| `L2 guarded policy file` | no path the policy kit's `guarded-paths.txt` lists at the commit's first parent, as below; with no policy kit, no path under `.governance/` |
| `L3 spec edit` | no path under any build's `spec/` folder, except a change confined to the spec's `gen:spec-records` region, as below |
| `L4 new surface` | no product path added; a rename counts as a deletion and an addition |

The figure of `L1` is the constant `RED_FIX_MAX_LINES` of `routed_commits.py`, read on 2026-12-25. The
number of files does not count. A fix that needs more than the limits allow is a unit, and takes a spec.

### A generated file

A generated file counts toward `L1` and `L2` unless its check passes. The grader leaves it out when all of
these hold:

- the commit before the fix already declares the file as a `[[generated]]` output in a kit's `kit.toml`;
- the fix does not change that `kit.toml`;
- the check declared there passes in a checkout of the fix commit.

So a fix may commit a large render, or the render of a guarded role file, and a hand edit of the same file is
refused. The check runs only for a commit that is over `L1` or `L2` without it, and takes a checkout, so such a
commit is slower to grade. A finding says why a generated file was counted:

```text
L2 guarded policy file: .claude/agents/gov-planner.md · counted, its check did not pass: .claude/agents/gov-planner.md
L2 guarded policy file: .governance/policy.json · counted, this commit changes tools/policy/kit.toml: .governance/policy.json
```

The first says to render the file again and commit the result. The second says why the check was not run:
commit the `kit.toml` change under a unit. Where the run-gates kit is missing or cannot answer, every file
counts, and one line says so.

What this does not see: a fix that changes a generator and its file to match, since the checkout runs the
commit's own generator, and a hand edit in a part of the file that the declared check does not compare.

`L2` reads the list that was in force when the commit was made: the one in the tree of its first
parent, at the path the list has in the working tree. So a line the commit itself removes,
the list still being present, still guards. Where that parent holds no list, the commit has no
parent, or the list lies outside the repository, `L2` reads the working tree's list.

The index generator writes one record row into a spec whenever a record is added, so `L3` leaves
that row alone. A spec's change is no spec edit when all of these hold:

- the commit modifies the spec in place: it is not added, deleted or renamed, and its mode is unchanged;
- before and after, the spec holds exactly one `gen:spec-records` marker pair, each marker a whole
  line, the open one first;
- every byte outside the region is unchanged, the two marker lines included.

Any other generated region, and any other change under `spec/`, is refused as before.

### Where a fix over a limit is refused

The commit and the push both refuse it, because no waiver excuses a commit once it is published. At the
commit, the `commit-msg` hook grades what the commit adds to `HEAD`, and one refusal lists every limit it
is over beside the trailer's own finding:

```text
routed-commits FAILED — this Red-fix commit is outside the inline lane's limits: L1 size: 92 line(s) over 2 path(s); the bound is 69 line(s)
routed-commits: the limits read what this commit adds to HEAD; to make an earlier commit smaller, run `git reset --soft HEAD~1` and commit again
routed-commits: the way out is a smaller commit, or a unit: `python tools/memory-tree/gov_record.py new spec <ID> --tier 1` writes its micro-spec. Commit the spec first, then this change under that id with no `Red-fix:` trailer
```

The last line names both ways out, and every refusal over a limit prints it once. Leave the `Red-fix:` trailer off
the commit you make under the unit: a commit that carries it is held to the limits even when it names a unit.

Git does not say that a commit is an amend. An amend that adds a little to an oversized commit passes
there, and is refused at the push. An amend that takes much away can be refused there although the result
would be inside the limits: reset as the second line says, then commit again.

At the push, the `pre-push` hook grades each `Red-fix:` commit that no remote-tracking branch of your clone
reaches yet, on every branch you push and before any bar runs. That covers an amend, a rebase, a
cherry-pick and a commit made with `--no-verify`. Over a limit it prints the findings and refuses the push:

```text
pre-push: REFUSING — a Red-fix: commit this push would publish is over the inline lane's limits, and once it is published no waiver excuses it (TOOL-aSingleRefusal-2).
```

A check that crashes, or ends in any other way that is no answer, refuses the push too. Its output is above
the refusal, which names each commit it could not judge. Repair the memory-tree kit and push again:

```text
pre-push: REFUSING — the red-fix limits check could not judge <sha8> (exit <n>), which this push would publish. Its output is above: repair the memory-tree kit and push again (TOOL-aSingleRefusal-5).
```

With the kit or python missing, a commit whose `Red-fix:` line is no trailer, or a listing that fails, the
push goes on, and one line says that the limits were not checked. A bar then grades the fix only on a push
to the default branch; on any other branch it goes out ungraded. An unattended
close under `LANDER_MODE = in-place` hands its bar the same base the push will use, so a green close means
what the push means. Under `primary` the push is the first to grade the range.

Grade one commit yourself with
`python tools/memory-tree/routed_commits.py --red-fix-limits <rev>`. It exits 0 inside the limits, <!-- usage: script:tools/memory-tree/routed_commits.py f60a87d3 -->
1 over one, and 2 when `<rev>` names no commit or the commit carries no trailer:

```text
routed-commits: red-fix limits · <sha> is inside all four · bound 69 line(s)
routed-commits FAILED — a Red-fix commit is outside the inline lane's limits:
```

Under the second line it prints one line per limit the commit is over, then the way out. The verb reads no waiver.

## The record

The fix's one account is a `red-fix` record in a build's `build/` folder, under the unit whose pass
the red followed or a unit of the build that last changed the fixed file. Write it through the
door, after the fix:

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and carries placeholders -->
```bash
python tools/memory-tree/build_records.py new red-fix --build <slug> --unit <id> \
  --leg "<leg name>" --red-line "<the failing line>" --commit <rev>
```

| Field | Value |
|---|---|
| `Leg` | the leg's name as the trailer spells it, from `--leg` |
| `Red line` | the line of the failure the fix clears, from `--red-line` |
| `Files` | the commit's paths, derived from the commit |
| `Commit` | the fix commit's full sha, derived from `--commit` |
| `Rerun` | derived from the bar runner's gate ledger, `gate-ledger.tsv` in the worktree's git dir, never typed |
| `Caused-by` | one unit id |

The door reads the leg's ledger row, the leg's last whole run in this worktree, and writes one of two
forms:

```text
green · run <run id> · head <40-hex sha>
OWED · VERIFYING · <reason>
```

It writes the green form only where that run's status is `ok` or `retried` and its head is the fix
commit or a descendant of it that `HEAD` holds. A missing ledger or row, a red status, a head before
the fix and a head off `HEAD`'s history each write `OWED · VERIFYING`, the reason naming which: the
leg is then due whole at VERIFYING, where the bar runs it. Run the leg whole before you write the
record to record it green. A record written before the door derived the line keeps its typed text,
which reads as neither form.

The door refuses, writing nothing, a rev that names no commit reachable from `HEAD`, a commit with
no `Red-fix:` trailer or none naming `--leg`, and an empty text flag. The record is the next
commit after the fix.

A path-less commit owes no record. An empty commit and any merge are path-less: the join reads
neither as touching a path, whatever a merge's resolution changed. The record's `Files` is the
change it accounts for, and such a commit holds none. The door refuses it and says why:

```text
commit <sha8> touches no path, so it owes no red-fix record and the join asks none
```

`python tools/memory-tree/build_records.py join red-fix` joins every `Red-fix:` commit reachable <!-- usage: script:tools/memory-tree/build_records.py#join 90d1c185 -->
from `HEAD` to its record, both ways. It exits 0 clean, 1 on a finding and 2 where git or the
records cannot be read, and its last line is the summary:

```text
build-records: red-fix join · <n> fix commit(s) · <n> record(s) · <n> owed · <n> path-less
```

The fix count is the commits that owe a record. A path-less commit is outside it: the join raises
no finding for it at any depth, counts it in the last field, and names it on every run, one line
per trailer value. A record whose `Commit` names a path-less commit is a finding, `J2`.

```text
build-records: red-fix join · path-less · <sha8> · <leg> · touches no path, so it owes no record
```

A fix at `HEAD` with no record is printed as `owed` and is no finding, because its record is the
next commit. With `--staged` the join grades `HEAD` alone and refuses that same fix, so the commit
after a fix is its record's. A path-less `HEAD` passes there, so the next commit is not held for a
record no door writes. The memory hygiene leg runs the join as its check 31, "a red fix has its
record".

That refusal is the pre-commit hook's. The hook runs the staged hygiene leg where the commit stages
a path under the memory root, and `build_records.py join red-fix --staged` by itself where it
stages none, so a product-only commit on top of an unrecorded fix is refused too. A hook copied
before it gained that second branch runs no join on such a commit, and the unrecorded fix is then
found by the next full hygiene run.

## Seen green after the fix

A red fix is done when its leg has run green whole at or after the fix. The `seen red-fix` verb
lists every red-fix record of a build's range and says whether that happened: <!-- usage: script:tools/memory-tree/build_records.py#seen fb7ce693 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and carries placeholders -->
```bash
python tools/memory-tree/build_records.py seen red-fix --build <slug> --base <rev> [--root <path>]
```

The range is the records of `--build` whose `Commit` is after `--base` and on `HEAD`'s history. A fix
before the base is not printed. Each record gets one line, and the summary is the last line:

```text
build-records: red-fix seen · <record stem> · <leg> · <SEEN|OWED|RED> · <held|bar> · <evidence or reason>
build-records: red-fix seen · <n> record(s) · <s> seen · <o> owed · <r> red
```

| State | When |
|---|---|
| `SEEN` | the record's `Rerun` is the green form, or the leg's ledger row reads `ok` or `retried`, at a head at or after the fix and on `HEAD`'s history |
| `RED` | the ledger row reads `fail` or `timeout` at such a head |
| `OWED` | anything else: no row, a head before the fix or off `HEAD`'s history, or a typed `Rerun` with no green run after it |

`held` marks a leg whose manifest row's `chunk` is `selftests`, which only the flagged bar runs. A
leg the manifest no longer holds reads `bar`. The verb exits 0 when every record is `SEEN` and 1 when
any is `OWED` or `RED`. It exits 2, naming the cause, when git, a record of the build or the leg
manifest cannot be read.

The unattended close reads the verb after its bar has run. What its `gates-green` item does depends
on what the verb found:

- Every record `SEEN`: the item is met.
- Every record that is not `SEEN` is a held `OWED` leg: the item is met, and the close lands that
  leg OWED. It prints the verb's lines and this line:

  ```text
  unattended: red-fix seen — a held OWED leg can be paid by its own granted suite run before the close; unpaid, the close lands it OWED, with one decision row naming it
  ```

- Any `RED` leg, or any `OWED` leg the plain bar runs: the item is unmet. That leg is the run's to
  fix, and its fix goes through the lane again. The summary's counts decide this, so a record the
  close could not place blocks too.

A held leg landed OWED is written in the run-state file as one `decision` row, the run's own pick,
which stops nothing. The row is written with the close's other records, so a close that another item
refuses writes none:

```text
decision · item <record stem> leg <leg> · reason no green run of this held leg at or after its fix stands on this branch, as none was allowed or none was made · pick land with the leg OWED
```

A close that reads the same thing again writes no second row. If the leg runs green before a later
close, that close writes one more row for the same item, ending `· pick land with the leg seen green`,
and the item's last row is the one that stands. A leg paid after the last close gets no row, and
the ledger holds its green. Landing a leg OWED runs nothing, so an owner who typed a refusal of slow
suites is never overridden by it.

The move into VERIFYING, and a resume at VERIFYING, print the same lines beside the owed-bar notice
and write nothing, so the run can pay a held leg with its own granted suite run before the close. A
verb that cannot run prints that the answer is unknown, and the item is then unmet. Where no
memory-tree kit resolves, the close stays met and says that no red-fix record can exist.

### Paying a held OWED leg

Those lines end with one more line for each distinct held leg that reads `OWED` or `RED`, naming the
command that pays it:

```text
unattended: red-fix seen — <leg> is payable here: bash <driver> --pay-leg <slug> --leg "<leg>"
```

The driver's `--pay-leg` verb runs that one leg, as the gate manifest spells it and under the leg's
own ceiling, and writes its row to the worktree's gate ledger in the bar's own form: <!-- usage: verb:unattended.sh:--pay-leg b1489d28 -->

<!-- run: no — runs the driver against a live run's state, and carries placeholders -->
```bash
bash tools/unattended/unattended.sh --pay-leg <slug> --leg "<leg name>"
```

After a green run the record reads `SEEN`; after a red one it reads `RED`, and the leg is the run's to
fix. The verb exits 0 when the leg ran green or every record naming it already reads `SEEN`, and 1
when it ran red or refused. It refuses, and writes nothing, before `VERIFYING` or after `LANDING`, for
a leg no red-fix record of the run's range names, for a leg the plain bar runs, and while the tracked
tree differs from `HEAD`. A suite that refuses to start, with exit 77, writes no row: the verb exits
77 and the leg stays `OWED`, so the close lands it named. A run that moves `HEAD` or leaves the tracked
tree dirty writes no row either. The verb exits 2 where the leg could not be started, where `HEAD` or
the manifest could not be read, or where the ledger row could not be written. It then writes no row
and leaves the leg as it read.

At `VERIFYING` and `LANDING` the unattended kit's `gate-guard.js` grants the leg's suite to the
session for this command, on the conditions it grants a touched kit's suite on;
[slow suites](slow-suites.md) says which. An owner's typed refusal of slow suites withholds that grant too, and the leg then lands
`OWED`.

The verb runs no leg. It reads the worktree's own ledger, so a green from an earlier bar in this
worktree counts. It does not check that a `SEEN` leg is still green at `HEAD`, and it does not see a
fix commit that has no record: the join's `J1` covers that.

## The switch

`bar.inline-red-fixes` in `.governance/policy.toml` turns the lane on or off. <!-- usage: policy:bar.inline-red-fixes 3272585d -->

| Value | What the lane does |
|---|---|
| `on` | the default: an open red admits the write, and a `Red-fix:` commit is admitted with no unit |
| `off` | the write gate's refusal stands as it was composed, and a pushed `Red-fix:` commit that names no unit is refused as `names no unit` |

```toml
[bar]
inline-red-fixes = "off"
```

Turning the key `off` reds nothing that landed: the commit grader applies the key to the pushed
range and never to the history, so a lane commit already in history is still admitted. The key is
read at the landed revision, so a branch cannot flip its own switch. A read the policy reader
refuses, or a value that is neither `on` nor `off`, leaves the write gate's refusal standing with
one line saying why. The write gate reads the key last: with no red open, or for a writer the lane
never admits, it does not read the key and the refusal carries no such line.
[The policy file](policy.md) says how a key is set and read.

Two parts of the lane run whatever the key reads, because they grade history and not the write.
The commit grader's limits pass grades every commit carrying the trailer and prints one
`red-fix limits · graded <n>` line per graded population on every run, `graded 0` included. The
join grades every `Red-fix:` commit against its record and prints its summary line on every run.
With the key `off` both still print, and both can still red. The `seen red-fix` verb and the
close's reading of it ignore the key too: a red-fix record already in the range is graded either way.
With the key `off` the `--pay-leg` verb still runs its leg and writes its ledger row. The move into
`VERIFYING` still prints each `is payable here` line. The close still writes its `OWED` and paid
`decision` rows. None of the three reads the key.

The `commit-msg` hook's grading does not read the key either. With the key `off` it still prints
its `routed-commits` lines for a message holding a `Red-fix:` line, and still refuses a value that
names no leg and a fix over a limit. It refuses no value the push would admit: with the key `off` the
push refuses every pushed `Red-fix:` commit that names no unit. The `pre-push` hook's grading of the
limits does not read the key.

## What it does not check

- Whether the write fixes the red. While any leg is open the write gate admits any product path,
  and it bounds nothing: the limits are the commit grader's.
- Whether the named leg was ever red. The gate ledger is per clone and untracked, so the commit
  grader reads none, and a trailer naming a real leg passes.
- Whether a later commit of the branch already fixed the red: a row at an unlanded ancestor of
  `HEAD` stays open until a run measures its leg again or the branch lands. Nor whether the tree
  the run graded was clean, nor a ledger edited by hand or a manifest edited in the working tree,
  each read as it stands.
- The limits do not see whether the change is a fix, a new surface made inside an existing file, a
  deleted path, or a record outside `spec/`.
- `L2` grades by the first parent's list, so it does not see a path the list gained after the commit
  or in it, whenever the commit lands, nor a path an earlier commit took off the list: a path unlisted
  in one commit, fixed in the next and relisted later passes. Nor does it see an edit of the list
  alone, since the list does not name itself, or the list's file mode, a symbolic link there being
  read as its target text. Where the list has moved, a parent holding none at its present path is
  graded by the working tree's list, which the graded run controls. A guarded list
  absent from the working tree, deleted by the fix commit or by any later one, leaves only the
  `.governance/` prefix, whatever the first parent's list holds.
- `L3` does not see what a fix commit writes between two unchanged `gen:spec-records` marker lines.
  The index generator's `--check` grades the region at the graded tip and never per commit, so a
  hand-written line there that a later commit removes is seen by nothing. Nor does `L3` see where the
  pair sits: a pair an earlier commit widened widens what a fix commit may write.
- The join does not check that the record is the fix's direct child, that `Rerun` or `Red line` is
  true, or that the leg was red. Nor whether a merge's resolution changed a file, or whether a
  path-less commit should carry the trailer at all: nothing refuses it at commit time.
- A leg manifest moved since a `Red-fix:` commit is looked for at the path `HEAD`'s conf names, and
  reads as absent.
- The `commit-msg` hook's grading does not read the switch, which the push grades, or an amend against the
  commit it replaces. It does not see a merge's message, a commit made with `--no-verify`, a message whose
  comment character is not `#`, or a cleanup mode that keeps comment lines.
- The `pre-push` hook's grading does not see a push made with `--no-verify` or a merge's own content. A fix
  published where your clone has no remote-tracking branch is graded as new.
