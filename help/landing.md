# Landings take turns

**What it is.** The lander, `push-main.sh`, lets one landing at a time hold the right to land. The right is
the **landing ticket**, one ref on the remote. A landing holds it from its prepared merge to its push, so no
other landing moves the default branch in between and voids that merge.

The ticket saves work. It never decides whether a push is right: the merge bar and the fast-forward rule do.

It is on where `.unattended.conf` reads `RUN_CLAIMS="on"`. Anywhere else the lander prints one line,
`no landing turn — RUN_CLAIMS reads 'off'`, and lands as it always did.

## How to use it

You do nothing new. Each landing command takes the ticket by itself:

| Command | What it does with the ticket |
|---|---|
| `push-main.sh --prepare --slug <slug>` | takes it, and keeps it once the merge is prepared; if it fails, it gives back what it took |
| `push-main.sh --land --slug <slug>` | renews it, drops it once the push landed, and keeps it if the landing failed |
| `push-main.sh --land --slug <slug> --records-after-close` | the same as `--land`; see [below](#land-the-records-of-a-landed-build) |
| `push-main.sh`, the attended landing | takes it before it fetches, and drops it when it exits |
| `push-main.sh --prepared`, `--carry` and `--post-merge <sha>`, which starts [the full bar on a landed commit](deploy.md) | nothing |

After a red bar the ticket is still yours, so you can fix the red and run `--land` again. The ticket does
not cover a fix that takes longer than its life. If you land with `python tools/loop/deploy_items.py land --build
<slug>` instead, a refused landing gives the ticket back at once, because the build returns to Test and
nobody should wait for that.

## When the queue holds your build back

The ticket lets one landing run at a time. Which build goes first is the landing queue's to say, and the policy
key `landing.order` sets the rule: see [help/loop.md](loop.md#when-several-builds-are-ready-to-land).

With `--slug`, `--land` and the attended landing ask the queue before they take the ticket. If another build
comes first, the lander names it, gives back a ticket your `--prepare` took, and exits 5. Nothing was pushed: run
the same command again when it is your build's turn.

The lander lands only when the queue says yes. If the queue cannot be asked, it stops, pushes nothing, leaves
your ticket as it was and keeps your build's place in the queue. Its outcome file reads `unreachable` in the first case and
`admission-error` in the second:

| What went wrong | Exit of `--land` | Exit of the attended landing | Then |
|---|---|---|---|
| the remote did not answer the queue's read | 3 | 2 | run the same command again |
| the queue refused a read, such as an invalid `landing.order`, or its program failed | 1 | 1 | repair what the lines above name |

One bad entry does not stop the queue. A commit on it that is no entry is passed over, on a line `landing queue — <sha> · passed over`.
A build whose own `README.md` or replacements cannot be read is passed over too, with why, and keeps its place: only that build is refused
until somebody repairs it.

If the lander ends without an outcome file, `deploy_items.py land` asks the remote what became of the landing. It reads `landed-ungated`
when the default branch contains your commit, however many landings came after it, `refused` when it does not, and `unreachable`, exit 3,
when the remote does not answer. After `unreachable` run the same command again: your build kept its place, and a commit that did land is
found.

Without `--slug`, without the loop kit installed, or where `RUN_CLAIMS` is not `on`, there is no queue to ask. The
lander then says `no landing turn — <why>` and lands without asking.

Once your build has landed, the lander takes it out of the queue, so the next build can go. If you run the lander again on a commit that
landed already, it pushes nothing and takes out only what that commit holds: work of the same build that you queued since keeps its
place. A landing that was held back, exit 5 or 6, is recorded as `held` and leaves the queue as it was. A landing that the queue
let go and a check then refused, such as a red bar, leaves the queue too, and joins at the end when you try again. If the lander says `queue exit
not written`, what it said of the landing stands, but the build keeps its place in the queue: run the command that line names.

## When another landing takes your ticket

A ticket runs out while a very long bar is still running, and another landing may then take it. A landing
with `--slug` pushes its ticket together with the branch, in one push that lands whole or not at all. So if the
ticket is no longer yours, nothing lands, and the lander names the new holder and tries again, up to
`GOV_PUSH_MAIN_MAX_RETRIES` times. A remote that does not support atomic pushes refuses every such landing.

## When another build holds it

The lander waits, and prints who holds the ticket and until when:

```text
push-main: landing ticket — build:aBuild holds it until 2026-12-23T14:03:07Z; waiting up to 10800s more for it
```

When the ticket is dropped or expires, the lander takes it in its turn and goes on. Ctrl-C ends the wait. If the wait
runs out, the lander exits 6 and nothing was pushed: run the same command again.

While it waits, a failed read of the remote is only one more poll. The wait goes on as if the holder were still
there, until a read answers, the wait runs out or the holder's ticket reaches its own expiry. If reads still fail
after that expiry, the lander goes on without a ticket and says so. If the last read that answered also listed a place
that could not be read, the lander first makes up to three more polls.

### Who is next

The landing queue described above says first which build may land. Among the landings that may, the ticket goes in the
order they started to wait. Each one holds a numbered place on the remote, and
only the lowest number may take a free ticket. A landing that comes while the ticket is free waits too if another one
is ahead of it, and names that one:

```text
push-main: landing ticket — it is free, and build:aBuild waits ahead at place 1, live until 2026-12-23T14:03:07Z; waiting up to 10800s more for it
push-main: landing ticket — this landing waits at place 2
```

A place lives 15 minutes, and its lander renews it while it waits. If that lander died, the place expires and the next
one goes on. You do nothing.

- **After exit 6** the place stays. The line says until when: run the same command again by then and you keep your number.
- **After Ctrl-C** the place stays until it expires. Run the command again before that and you keep your number. If you do
  not come back, the others may wait up to 15 minutes for you.
- **A lander older than this order** reads no place. It can still take the ticket first, until its checkout has the new
  version.
- **Two landings that start within seconds of each other** can get their numbers either way.

### Who the holder is

The ticket is on the remote, so everyone who can read the remote can read it. It names one of these:

| Holder | Landing |
|---|---|
| `build:<slug>` | one run with `--slug` |
| `attended:<12 characters>` | an attended landing with no `--slug`; the characters are a digest of the machine name and the clone's git directory |

The machine name and the path are never in the ticket. The attended landing prints them beside its digest in its
own terminal, on the line that says the ticket was taken, so you can match a digest to a clone.

## Land on a branch other than the default one

Builds land on the remote's default branch unless that branch says otherwise. To keep the default branch as it is and
land builds on another one, a person adds one file **on the default branch** of the remote:

- The file is `.governance/landing-branch`.
- It holds one line, the short name of the branch, for example `release-train`. That branch must exist on the remote.

Then each clone fetches: `git fetch <remote>`. From then on every tool that works from the clone uses the named branch: the policy
file is read there, the hooks are copied from there, the lander lands there and the push hook guards it. The clone's
`<remote>/HEAD` may keep pointing at the default branch.

`GOV_DEFAULT_BRANCH`, where it is set, still wins wherever it won before. A copy of the file on another branch is not
read. To go back, remove the file on the default branch and fetch.

The lander reads the file again after its own fetch. Where that brings in another answer, it stops before it pushes
anything and says that the landing branch changed: run it again, an attended landing from the branch it names now. A merge
that an earlier attempt of the same run made stays on the checked-out branch.

When a tool cannot follow the file, it refuses and names it. It never falls back to `main`:

| The line says that `.governance/landing-branch at <ref>` | What to do |
|---|---|
| `does not hold one line naming one branch` | correct the file on the remote's default branch, then fetch |
| `cannot be read in this clone` | fetch that commit |
| `names <branch>, and this clone holds no refs/remotes/<remote>/<branch>` | run the `git fetch` the line prints |

**Who can change the file.** A person, on the remote itself: through a pull request, or an edit on the remote's own page.
The push hook refuses an ordinary push that adds, changes or removes the file on the remote's default branch, so a run
cannot choose where it lands. Any other branch may carry the file, so a merge of the default branch into the landing branch
goes through.

| The refusal | What to do |
|---|---|
| `landing-declaration`: this push `adds`, `changes` or `removes` `.governance/landing-branch` on the default branch | take the change out of your push; a person makes it on the remote. The hook is local and `git push --no-verify` skips it |
| the same, and this push `may change` the file | your clone lacks the remote's tip: `git fetch <remote>`, then push again |
| the same, and the remote `did not say which branch is its default` | push again when the remote answers |

Only branch protection on the remote holds the file against a push that skips the hook. More limits:

- A forced push from a clone that never fetched the file can remove it unseen. A change of the file's mode alone is not seen either.
- A tool that works offline trusts the clone's copy of the remote's branches, which `git update-ref` can move.
- Where a clone's `<remote>/HEAD` points at the landing branch itself, the copy of the file on that branch is the one read.

## Whose commit a merge is

`push-main.sh --carry --slug <slug>` lists the commits a landing would publish that came in through your local
default branch, and the build each one belongs to. A commit of another build is marked `FOREIGN`. So is one that
names no build, shown as `unknown`. One such line makes `--carry` exit 1, and `--land` refuses.

The build folders a commit touches decide first, then a claim at the head of its subject. A file moved from one
folder to another counts in both.

**A merge that its folders or its subject give to your build** keeps that only when all three of these hold.
Otherwise it is `unknown`, and so `FOREIGN`:

1. It has exactly two parents.
2. Every commit its second parent brings in is your build's. Commits already on the remote do not count, and a merge
   among the rest is listed on its own line.
3. Its content is what `git merge` makes of the two parents by itself, apart from these files:
   - files in your build's own folder;
   - generated files: those marked `merge=ours` in `.gitattributes` on the remote's default branch, and all under
     `map/generated/` in the memory folder;
   - files git reported a conflict in, unless they are in another build's folder.

When your merge is refused, make it again and put any extra edit in a commit of its own.

The check has three limits:

- A conflict you resolve wrongly in shared code passes unnoticed.
- A bad edit inside a generated file passes unnoticed. A generated file in another build's folder can pass the same
  way.
- It does not check who made the merge.

**A merge that has neither** belongs to the build of its first parent when all four of these hold:

1. It has exactly two parents.
2. Its first parent is not on the remote's default branch yet.
3. Its second parent is already on the remote's default branch.
4. Its content is what `git merge` makes of the two parents by itself, with no conflict.

So your own clean merge of the default branch into your work is yours, whatever its subject says. Any other commit
that names no build stays `FOREIGN`. That includes a merge where you resolved a conflict, used `-s ours` or changed a
file by hand, because such a merge can undo what another build landed.

For both kinds of merge, the check makes git's own merge with the `.gitattributes` of the remote's default branch. Where
your branch has other merge rules, your own clean merge can be refused:

- If your branch changes a merge rule, land that change first.
- If the default branch has just marked a file `merge=ours` that you also changed, name your unit in the merge's
  subject, `merge: <unit id> <text>`. The file then counts as generated.

With a git that has no `--attr-source` option, every merge of either kind is refused.

## Release an abandoned landing

A build that prepared and will not land keeps others waiting until its ticket expires. Drop it by name:

```text
push-main.sh --release --slug <slug>
```

It prints the ticket it dropped and exits 0. It exits 1, and changes nothing, when the remote holds no
ticket, when another build holds it, or when the ticket is off here. It exits 3 when the remote did not
answer. An attended landing's ticket has no release verb: it is dropped at exit, or it expires.

## Land the records of a landed build

After a landing, the build's run gives its lease up. The lease ends for good, or it goes to the next run when the landing
[left units for another run](deploy.md#when-units-are-left-for-another-run). Then `--land --slug <slug>` refuses the build:
you hold no lease to check the landing against. The record of the close itself can still be owed. [`--deploy close`](deploy.md#when-the-close-waits)
lands it for you, with this command:

```text
push-main.sh --land --slug <slug> --records-after-close
```

It lands only when both of these are true. It checks them before it takes the ticket and again before it pushes:

1. The build's lease reads `terminal` in `unattended.sh --claims`. Or the build's newest landing left units for another run,
   and the lease is handed over, gone or held by that run.
2. Everything it would land is a record of that build, in the build's own folder, or the index `memory/LIVE.md` which the commit hook
   renders again, and the build has a landing record. A file that a merge brings in from elsewhere is none.

Otherwise it prints `--records-after-close refused for '<slug>'` with the reason, exits 1 and pushes nothing. The same goes
when it cannot read one of the two, and when this session holds the lease: land without the flag then. With any other command, or given twice, the flag is an argument error, exit 2. It does
not ask the landing queue, because records wait for no order, but it takes the ticket and runs the merge bar.

## Settings

Both are environment variables, one to six digits of seconds. Any other value stops the lander with exit 2.

| Variable | Default | Meaning |
|---|---|---|
| `GOV_LANDING_TICKET_LIFE` | `10800`, three hours | how long a ticket lives after its last write; every machine must use the same value |
| `GOV_LANDING_TICKET_WAIT` | the life | how long to wait for another landing; `0` stops at once with exit 6 and takes no place |

## What the other lines mean

- `landing ticket — not taken: <why>; landing without one` — the ticket could not be read or written, for
  instance because the remote refuses the ref. The landing goes on without it, and removes its own place first, so that
  nobody waits behind it.
- `landing ticket — no place kept: <why>; waiting on without one` — the remote refused the place three times. The
  landing still waits for the ticket, behind every landing that has a place.
- `landing ticket — it is free, but place <n> could not be read; waiting up to <s>s more for it` — the remote lists that
  place but did not send it. A landing that is ahead of yours may wait there, so the lander asks again, and after three
  more polls it goes on without the place.
- `landing ticket — it is free, but place <n> could not be read, and the wait of <s>s is over` — the same, but your wait
  ended first: the lander exits 6 and nothing was pushed. The place's expiry does not help here. With
  `GOV_LANDING_TICKET_WAIT=0` the lander exits 6 each time until the remote sends the place;
  a wait of 30 s or more goes on without it.
- `landing ticket — place <n> could not be read; going on without it` — the remote lists that place but did not send it,
  in several tries. The landing held back while it tried. From here on it ignores that place, so it may go ahead of the
  landing that waits there.
- `landing ticket — place <n> not removed: <why>; it expires` — the landing waits no more, but its place is still
  there. While the ticket is free it can hold others up, until it expires.
- `landing ticket — not dropped: <why>` — the landing is over and its ticket may still be there: the remote
  refused to drop it, or could not be read. The ticket expires, or `--release` drops a build's.
- `the merge of '<branch>' onto <remote>/<default> at <sha8> was REFUSED, and not by a conflict` — git or a hook refused
  the merge that `--prepare` makes, and said why in the lines above. A hook does so when the branch holds a
  [commit that breaks a rule](commit-checks.md#a-product-commit-names-a-specced-unit). The branch is unmoved and
  checked out: repair what is named there on it, then run `--prepare` again. A merge that conflicts says `CONFLICTS`.
- `<remote>/<branch> moved while <holder> held the ticket` — a push did not wait for the ticket, by
  `git push --no-verify` or from a lander older than the ticket. The commits listed below the line reached the
  branch after the ticket was taken. Run `--prepare` again.

## What it does not do

It does not refuse a push that ignores it. It cannot help a bar
that runs longer than the ticket's life: the ticket expires, and another landing may then take it. An attended
landing with no `--slug` then lands as it would without one, since it pushes no ticket.
Anyone who may push to the remote may write or drop the ticket and the places.

The refs are `refs/gov/landing-ticket/<branch>` and `refs/gov/landing-place/<branch>/<n>`.
