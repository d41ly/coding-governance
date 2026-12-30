# The landing record

**What it is.** One small record on the remote for each commit that landed on the default branch: which build landed,
which units, whether a merge bar certified it, and what the checks after the landing said. Every machine that can read
the remote can read it. Without it, only the machine that ran the lander knows how a landing ended.

It is on where `.unattended.conf` reads `RUN_CLAIMS="on"`. Anywhere else the command prints
`landing — not written: RUN_CLAIMS is off` and changes nothing.

## Record a landing

Run this after the lander returns, from the clone that landed:

<!-- run: no — writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy record <slug> <sha>
```

```text
landing — 1a2b3c4d · recorded · from 9f8e7d6c
```

The last word is the default branch's tip before the landing. Running it again is safe: it prints `already recorded` and
changes nothing. <!-- usage: verb:unattended.sh:--deploy 7800d45c -->

Another machine may record the landing instead, when it takes over the build. It cannot see whether a bar ran on the
first machine, so it does not guess. The record reads `landed-ungated`, and `pre-push` says
`ungated · no outcome record on this node`.

| Exit | What it means |
|---|---|
| 0 | recorded, recorded already, or `RUN_CLAIMS` is off |
| 1 | the commit is no landing, or the record already there is refused. The line says which |
| 2 | nothing was written, for example because the remote did not answer. Run it again |

The build needs a run-state file with its `units-at-landing` line at the landed commit, which `--close` writes. Without
it the command exits 2, because it cannot say what landed.

## Read a landing

`python tools/loop/deploy_items.py read-landing <sha>` prints one line per field, a tab between name and value.
<!-- usage: script:tools/loop/deploy_items.py#read-landing a8bf245d -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and carries placeholders the shell reads as redirects -->
```bash
python tools/loop/deploy_items.py read-landing <sha>
```

| Field | What it holds |
|---|---|
| `sha`, `builds`, `units` | the landed commit, its build and the build's units |
| `outcome` | `landed-gated`, `landed-ungated` or `nothing-pushed`: see [Read how a landing ended](loop.md) |
| `pre-push` | the id of the bar that certified the push, or `ungated` and why |
| `core` | what the full bar on the landed commit said, `green`, `red` or `refused`, and `pending` until something reads it |
| `patch-key` | the key of the red that a patch should fix, else `-` |
| `closes` | when the build closes, the policy key `build.closes` at the landing |
| `distill` | what that deploy step said, `pending` until it runs |
| `review` | `unfired` until a review is started or found not to be asked for, then `not-placed` and the policy value that asked for no review, `pending` while a review runs, or `disposed` with its count of findings and its report: see [Review a landing](#review-a-landing) |
| `carries` | [what the landing brought in](#see-what-a-landing-carried), `-` until it is worked out |
| `handover-epoch` | the epoch at which `unlease` [handed the build's lease over](#when-units-are-left-for-another-run), a number that rises each time another run takes the lease. `-` when it did not hand it over |
| `record-epoch` | the epoch at which this landing held the build's lease, written with the record and never changed. `-` when the build had no lease |

Three answers are not a record:

- `absent`: nobody recorded this landing. That does not mean that the landing failed.
- `refused`: the record cannot be trusted, and the line says why. Everyone who may push can write one, so a record is
  refused when it names another commit, when its fields are not exactly the ones above, or when the default branch does
  not contain the commit. These two exit 1.
- `dead probe`: the remote did not answer, or git could not read the record it sent, so nothing is known. The line says which, and
  repeats what git said. Run it again. This exits 2.

## See what a landing carried

`--deploy carries` writes down which commits a landing brought to the default branch. The walk, `--deploy run`, does it for you right
after the landing is recorded. By hand, run it after `--deploy record`:

<!-- run: no — writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy carries <sha>
```

```text
landing — 1a2b3c4d · carries set
carries: <the tip before>..<sha> · 12 commit(s)
```

The first part is a range of git: `git log --no-merges <the tip before>..<sha>` lists the commits. The number leaves merges out
and counts the lander's own commits, such as `mint:`. These words may follow it:

| Words | What they mean |
|---|---|
| `squash: lossy · <n> commit(s)` | that many commits of the landing are squashes that lost the trailers of the commits in them. See [Squashed commits](#squashed-commits) |
| `outside: <n> commit(s)` | that many commits came to the default branch since the last recorded landing, and no landing names them. The squash button of a host such as GitHub leaves one. The command looks back 200 commits at most, and says nothing before your first recorded landing. A landing that nobody recorded can show up here too |
| `prior-derived` | this machine did not land the commit, so it read the tip before it from the history. If the landing made no merge, the range can start too early |

When nothing says which tip the landing was made on, the field reads `- · prior underived` and holds no range. That is so on a machine
that did not land the commit, where the history holds no merge the lander prepared.

A second run changes nothing, and a machine that has to guess, or cannot tell, never replaces the range of the machine that landed. The exits are
those of [`--deploy field`](#fill-in-a-field), and 2 also means that the range did not read, for example because the remote did not answer.

## Squashed commits

`git merge --squash` puts the messages of the squashed commits into one message, as indented text. Their trailers, such as
`Pass:` or `Decided:`, are then text too, and no tool reads them. The policy key `commits.squash` says what happens:

| Value | When you commit the squash | When it lands |
|---|---|---|
| `re-emit-union`, the default | the commit hook writes the trailers again at the end of the message, each one once, and `Gov-Squash: union` last | a squash without that last line lands, and the landing record says `squash: lossy` |
| `refuse` | nothing | the lander refuses any squash and pushes nothing, exit 1 |
| `accept-loss` | nothing | every squash lands, and the landing record says `squash: lossy` |

The hook is gov's own `.githooks/prepare-commit-msg`, and the installer does not copy it, since you may have a hook of that name. To
have the same in your project, let your hook append the lines that the loop kit's `deploy_items.py squash-union <message file>` prints,
when git calls it with the source `squash`. Without that, every squash of yours lands as `squash: lossy` under the default.

The hook leaves out `Gov-Session:`, `Gov-Act:`, `Gov-Unit:` and `Gov-Item:`, because they say who made one commit. It leaves out
`Pass: none` when another commit of the squash names a unit. It never stops a commit: if it cannot work, it prints one line that
ends in `so the trailers of the squashed commits were not written again.`

Let git write the message. Commit a squash with `git commit` or `git commit --no-edit`, not with `-m`. With `-m` the hook does
not see a squash, and nothing can recognize one whose message you wrote yourself. The lander does not see a squash that you
make with a button on your host, so `refuse` cannot stop that one. The next landing counts it as `outside`.

Under `refuse` the lander also refuses when it cannot check, and its line says why. Under the other values it says so and goes on.

## Say where a commit is published

When you publish something that shows one landed commit, such as an atlas or a report on a page, write down which commit it was:

<!-- run: no — writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
python tools/loop/deploy_items.py publish <sha> <url>
```

```text
publish — recorded · 1a2b3c4d · https://example.invalid/atlas
```

You run it, after you publish. It publishes nothing itself. It writes one [release record](release.md) for the commit, in the
environment `artifact:<url>`, which no release step ever promotes to. The second time it prints `publish — already recorded` and
writes nothing. <!-- usage: script:tools/loop/deploy_items.py#publish 2797aa08 -->

**The whole address goes into a record that everyone who can read the remote can read.** So the command refuses, exit 2, an
address that is not `https`, one with a user or a password in it, and one with a parameter named like a credential, such as
`token` or `sig`. It cannot tell a secret in the path, so do not use an address that has one. It also refuses a commit that
the default branch does not contain, and it needs the integrations kit.

## Check the landed commit

The bar before a push may run only some of the checks. After the landing, this command makes sure that the full bar runs
on the landed commit, and copies its answer to the landing record:

<!-- run: no — starts a full bar and writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy core <slug> <sha>
```

```text
push-main: post-merge bar started on 1a2b3c4d — pid 4711, log .git/gate-post-merge-1a2b3c4d.log
core — 1a2b3c4d · running
```

The bar takes as long as any full bar, and runs on its own. Run the command again later: it starts no second bar, and
once the first one ends it prints the answer. If your project sets no `GATE_POST_MERGE`, this command is what starts the
bar. With `GATE_POST_MERGE=ci`, it reads your remote CI instead. It starts the bar on this machine only when that answer
does not count as proof, or when no CI reader is set up and `policy-file.on-missing-expansion` reads
`fallback-reported`.

| The line says | What happened | Exit |
|---|---|---|
| `green` | the record's `core` reads `green` | 0 |
| `red · patch <key>` | `core` reads `red`, and one patch request is filed under that key, however often you run the command | 0 |
| `running` | the bar has not finished | 3 |
| `refused` | the bar could not judge the commit. It is run once more after a fetch | 3 |
| `refused · twice` | `core` reads `refused`, and you get a question to answer | 4 |
| `… · record pending` | a `green`, `red` or `refused · twice` line ends so when the landing has no record yet. `--deploy record` copies the answer when it creates one | that line's |
| `no verdict` | the bar has run longer than the policy key `runtime.act-ceiling` allows, or this machine does not know when it started, and you get a question to answer | 4 |
| `no answer`, `dead probe`, `not started`, `not recorded` | nothing is known or nothing was written. Run it again | 2 |

A `green` also opens the release slot, and prints `release slot — 1 runner(s)` above its own line. The runner is a
[release](release.md) tick in a process of its own, and it does nothing until you list an environment. Whatever it does,
the answer of this command is the same.

Exit 0 means that the answer is on the record, or that `--deploy record` will put it there. It does not mean that the bar was
green. Read the line.

The answer also stops later pushes, if your project sets `GATE_POST_MERGE`: a red is published on the remote as
`refs/gov/bar-red`. If that publication fails, the command tries it once more and then asks you.

The question comes as an owner item named `core-verdict`. Nothing runs when you answer it. To answer `rerun`, run
`bash tools/run-gates/post-merge.sh <sha>` and then the command above. `leave-open` leaves the landing as it is.
Answer this item, and each other one on this page, with `python owner_items.py answer <id> <option>`, from the runtime kit's folder and
at your own terminal. That is the only answer that counts: a decision typed into the mailbox another way is refused or read as none.
<!-- usage: script:tools/run-gates/post-merge.sh f12adbc0 -->

`python tools/loop/deploy_items.py read-core-verdict <sha>` prints the answer alone, on any machine that can read the
remote: `verdict`, `published` and `run_id`, one per line, or `verdict none` when no bar has answered yet.
<!-- usage: script:tools/loop/deploy_items.py#read-core-verdict dd32d830 -->

### When a red is settled

A red on the landed commit stays open until something settles it.
`python tools/loop/deploy_items.py core-settled <sha>` says whether anything has. It exits 0 for settled, 1 for open and 2
when it could not find out. [The deploy step `close`](#when-the-close-waits) refuses to close a build on an open red.
<!-- usage: script:tools/loop/deploy_items.py#core-settled 39c250bb -->

| It prints | Why |
|---|---|
| `settled · green` | the bar on the landed commit was green |
| `settled · patch-green <sha>` | the patch build landed on top of it, and the bar on that landing was green |
| `settled · excepted <record>` | an exception record excuses this landing, and the policy key `core.exceptions` allows it |
| `open · filed <key>` | the patch is filed and has not landed green. Another build's green does not count |
| `open · unfiled` | nobody filed a patch. Run `--deploy core` |
| `open · no verdict` | no bar has answered |

To excuse a red, write an exception record that names the landing:

<!-- run: no — writes a record into a build folder, and carries placeholders the shell reads as redirects -->
```bash
python tools/memory-tree/build_records.py new exception --build <slug> --unit <unit id> --principle principle.p16 --excuses landing:<sha> --reason "<why>"
```

## Check the decision rows

After a landing, one step checks that the build's major decisions reached the decision log. Nothing writes those rows
yet, so there is nothing to check, and the step says so instead of passing:

<!-- run: no — writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy distill <slug> <sha>
```

```text
landing — 1a2b3c4d · distill set
distill: unarmed · stand-in dScopedBuild · <sha>
```

`unarmed` is not a pass. It means that nothing was measured at that commit, and it names the build that will bring the
check. The deploy goes on to its next step. Running the command again changes nothing.

`python tools/loop/deploy_items.py check-distill <sha>` reads the field back. While nothing can be checked, any other
value in it is refused with `empty join read green`: the step never ran, or somebody recorded a pass that no check made.
<!-- usage: script:tools/loop/deploy_items.py#check-distill 79e81b7b -->

The exits of `--deploy distill`:

| Exit | What it means |
|---|---|
| 0 | the line is recorded, or `RUN_CLAIMS` is off |
| 1 | there is no record of this landing, or the field read back claims a pass |
| 2 | the landing is another build's, or the remote did not answer. In the second case, run it again |
| 3 | the record is refused, or three writes in a row were lost |

## Run the deploy steps

A landing is not the end of a build. The steps around it run in one order, and one command runs them:

<!-- run: no — writes refs on the remote and commits, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy run <slug> --to-land
bash tools/unattended/unattended.sh --deploy land <slug>
bash tools/unattended/unattended.sh --deploy run <slug> <sha>
```

The first form runs the steps before the landing: run it after the last `--prepare` and before `--close`. `--deploy land`
is the landing: run it after `--close`, and then `--landed`. The last form runs the steps after the landing. `--landed`
prints it for you as its last line, with the commit filled in.

| Step | What it does | It stops the run when |
|---|---|---|
| `current` | checks that a green bar still stands for the tree you are about to land, and keeps the answer at `refs/gov/comparison/<sha>` | the bar is red, the default branch moved since, or a commit after the landing merge changed more than records. Exit 1: prepare and test again. Exit 2: nobody knows. No bar ran on this tree, its verdict is held, or the remote did not answer; the line says which, and nothing is kept |
| `mandate` | checks that the owner let this build land, by the policy key `autonomy` | nobody did. Exit 1 |
| `parents` | checks that every parent build has landed | one has not, exit 3, or one ended without landing, exit 4 |
| `land` | puts the build in the landing queue, then runs your lander once. No `run` form includes it | another build or a parent is ahead, or the remote did not answer: exit 3, run it again. The merge bar refused: exit 4, prepare and test again. The queue could not be asked: exit 3, and you get a question to answer. Repair what the lander named, then run it again |
| `core` | the full bar on the landed commit, described above | the bar still runs, exit 3, nobody could answer, exit 2, or you got a question to answer, exit 4. The `record` step runs first, so the landing has its record, `core` reading `pending`, for as long as that takes. If that step fails, the run ends on its exit |
| `record`, `distill` | the record, and its line on the decision rows | the write failed |
| `recommend` | records whether this landing should be reviewed, one record per landing, committed on your branch. No signal is read at this stage yet, so it says `unarmed` | another change is staged, or the commit was refused. Exit 2 |
| `review` | asks whether your policy wants this landing reviewed, and [starts that review](#review-a-landing) | a review is wanted and not finished. Exit 3 |
| `notify` | makes sure that each build that depends on this one was told of the landing, once | a message could not be posted. Exit 1 |
| `released` | checks that the release your build waits for has verified, where `build.closes` asks for one. By default it asks for none and passes: see [Wait for a release before the close](#wait-for-a-release-before-the-close) | the release has not ended and `build.release-hold` reads `whole-close`. Exit 3 |
| `snapshot` | saves the build's card in the build folder, one commit on your branch | the card was not saved. Exit 2 |
| `unlease` | copies the build's mail into its folder, lands that copy, deletes the mail from the remote, and ends the build's leases, or [hands them over](#when-units-are-left-for-another-run) | the copy could not land. Exit 3, and nothing was deleted |
| `close` | records that the build is over, and lands that record | one of its four conditions does not hold. Exit 3 |

You can also run one step alone, with its name in place of `run`: `--deploy current <slug>`.

A step that has no command yet prints `unarmed`, and one that another build will bring prints `stand-in`. Neither is a pass.
The run goes on past both.

The lander also works without `--deploy land`: `push-main.sh --land --slug <slug>` lands the build and gives it no place in
the queue. A build landed by `LANDER_MODE="primary"` has no prepared merge, so it always lands that way, by
`push-main.sh --slug <slug>`.

**Exit 3 means wait, not failure.** Run the same command again later, on this machine or on another. Each step finds what
it did before and does it once, so nothing is posted, landed or deleted twice.

Run the last form from a clean run branch that holds the landed commit, not from the default branch. `unlease` makes a
commit there and lands it with your lander, so the merge bar checks it like any landing. One landing is enough when nothing
holds the close: it carries the record that the build is over. Otherwise [`close` lands that record
later](#when-the-close-waits), and it works from any tree.

### If the machine stops in the middle

The build's lease stays live after `--landed`, until `unlease` ends it. If the session that landed the build dies, another
one can take the build over once the lease is stale, and run the last form:

<!-- run: no — writes a lease on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --lease take-over build <slug>
```

After `unlease`, the lease reads `landed` for good. Nobody can take that build again, and `--lease prune` never deletes the lease.

### When units are left for another run

A landing can leave units `DEFERRED`: a spec run leaves all of them, and a build run may leave some. The build is not over
then, so `unlease` ends nothing for good. It hands over the build's lease and the lease of each deferred unit, which then
read `released`, and it prints `build lease released`. The next run of the same build takes them with
`--lease acquire build <slug>`. A unit that was finished still reads `landed`.

`unlease` also writes the epoch of that hand-over to `handover-epoch` on the landing record. `close` compares it with the
epoch of the lease now, so this run closes as any other, whether or not the next run has taken the lease. That includes a
`close` that comes later, for example because the bar on the landed commit was red when `unlease` ran. It prints
`check_unleased — carried · epoch <now> ≥ <at the hand-over>`.

`close` does not take that number on trust. The lease's own history must say that this landing handed the lease over at it,
and it may not be below `record-epoch`. If one of them fails, `close` is held and prints `forged · handover-epoch` and
why. To see what the history says of an epoch, run this. It writes nothing, and exits 1 when no landing handed the lease over there:

<!-- run: no — reads a lease on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --lease released build <slug> <epoch>
```

```text
lease — <slug>/build · handed over · epoch 1 · <landed sha>
```

If the machine stops in the middle, run `--deploy unlease <slug> <sha>` again, on any machine. It finds the hand-over in the
lease's own history, writes the epoch and prints `already handed over`. It does not touch the lease or the mail of the run
that has the build now.

| `unlease` prints, with exit 2 | Then |
|---|---|
| `… which the landing record of <sha> does not say: run --deploy record …` | there is no landing record. Run `--deploy record <slug> <sha>`, then `unlease` again |
| `… which the landing record of <sha> does not say: ask again` | the remote did not take the write, or the record is refused, and the line above says which. Run it again |
| `… waits in this node's queue …` | the remote was away. Run `--lease flush`, then `unlease` again |
| `… whether <sha> carries a unit forward did not read: … dead probe …` | the build's README is not readable in that commit: the commit is not in this clone, or the units table there has no row. Fetch the commit, or check the `<sha>`. Until then the lease stays as it is, because ending it cannot be undone |
| `… it was released by hand …` | somebody released the lease without `unlease`. Take it with `--lease acquire build <slug>`, then run `unlease` again |

### Review a landing

A landing can be reviewed after the push. The review never blocks the push: it blocks the end of the build. By default
no landing is reviewed. One of these asks for a review:

- the policy key `review.deploy` is `owed`, or it is `owed-above-tier` and the build has a Tier-2 unit;
- the policy key `review.breakpoints` names `item.deploy.notify`;
- you placed a `landing review` with your request.

The policy and the build's folder are read as they were in the landed commit. What you change later counts for the next
landing.

The step `review` of the walk decides, always just before `deploy.notify`. You can also run it alone, with `--deploy review <slug> <sha>`.
The `position` of a breakpoint does not move that step. A breakpoint whose `position` is another item places no review of the landing.

| It prints | Exit | What it means |
|---|---|---|
| `review — <sha> · not-placed · review.deploy=<value>` | 0 | nobody asked for a review, so nobody reviewed this landing. The walk goes on |
| `review — <sha> · pending · <cause>` | 3 | a review was started. The walk stops here |
| `review — <sha> · pending · fired already` | 3 | a review was started before and its report is not filed yet. No second one starts. The line above it names the wait on it and its deadline, or says `the owner holds it` once that deadline has passed |
| `review — <sha> · disposed · <n> finding(s) · <report>` | 0 | the review is finished. The walk goes on |
| `review — <sha> · unfired · pin refused · <class> · <why>` | 3 | a review is asked for and none can run, because this machine finds no range of commits to review. `linear-history` is the usual class: the landing has no merge that the lander prepared, and another machine landed it. Nothing was started. You get one owner item, `landing-review-stalled`. Run the walk on the machine that landed the commit, or end the review with `dispose-with-reason` |
| `UNATTENDED check 26 FAILED` or `check 37 FAILED` | 1 | the review could not be started, and the line says why. `review` keeps its value |
| `landing — <sha> · absent` | 1 | there is no landing record yet. Run `--deploy record` first |
| `landing — <sha> · refused · <why>` | 1 | the landing record cannot be trusted, and the line says why. Nothing was started |
| `landing — <sha> · dead probe · <why>` | 2 | the remote did not answer. Nothing was started. Run it again |
| `deploy.review — refused · <why>` | 2 | the policy or the range did not read, as in a shallow clone, where the line names `git fetch --unshallow`, the landing is another build's, or `review` holds a value that no step writes. Nothing was started |

**When a review never comes back.** A started review has as long as the policy key `flow.wait-ceiling` allows. Past that you get one
owner item, `landing-review-stalled`, and nothing runs when you answer it. For `re-fire`, start the review once more with the command
below. It refuses, exit 2, a review that is not `pending`, but for one that `close` calls `pin now answers`, below. For
`dispose-with-reason`, end the review with the command `dispose-with-reason` further down this section.

<!-- run: no — starts a review and writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy review <slug> <sha> --refire
```

**`not-placed` is not a clean review.** `close` then prints `landing review — <sha> · not placed · <value>`, so you can see that
nobody looked, and it lets the build close.

**`close` checks what `review` says.** It asks again whether a review was placed on this landing, and it looks for the report on
the default branch. If `review` does not match, `close` prints `held · check_landing_review · ` and one of these words:

| `review` reads | `close` prints | When |
|---|---|---|
| `not-placed · …` | `forged` | the policy, or your request, asked for a review of this landing |
| `disposed · …` | `forged · path` | it names no report, the report is not on the default branch, its name does not end in `.md`, or it is not directly in `memory/builds/<slug>/reviews/` of this build |
| `disposed · …` | `forged · verdict` | the report does not have exactly one `## Verdict:` line, that line says something other than `CLEAN`, `CLEAN WITH FIXES` or `BLOCKED`, or it says `BLOCKED` and `review` counts 0 findings |
| `disposed · <n> finding(s) · …` | `forged · count` | the report's table confirms more findings than `<n>`, or fewer, or the table does not read. Or the report's own `review-shape` line, above the table, says `confirmed=` another number than the table has confirmed rows. Or the report has no table, and either its verdict is not `CLEAN` or that line says anything but `confirmed=0`. Or the table lists nothing, or no `confirmed` finding while the verdict is not `CLEAN`. Or it lists a finding whose verdict is neither `confirmed` nor `refuted` |
| `disposed · …` | `forged · landing` | the opening of the report, below its first line and above its `## Verdict:` line, does not state the range of this landing, or it states another range too. Or its first line does not start with `**Serves:** diff-review`, so it is not the review of a change |
| `disposed · …` | `range unreadable` | the opening of the report states a range with a name at one end, such as `<base>...HEAD`. A name moves, so no machine can say which commits were read. Repair it as a `forged` one. Running `close` on another machine does not help |
| `disposed · …` | `unpinned · <why>` | this machine did not land the commit and cannot tell where the range starts. The report may be sound: run `close` on the machine that landed it. If that machine is gone, repair it as a `forged` one |
| `disposed · …` | `pin refused · <class> · <why>` | the same, on a machine that finds no range at all. `<class>` says why: `linear-history` when no merge of the lander is there to read, `run-records` when the landing changed no `RUN.md` of a build, which no machine can repair. End such a review with `dispose-with-reason` |
| `disposed · …` | `pin now answers` | somebody ended the review with a reason, since no range of commits was there to review, and this machine finds one now. So the landing can be reviewed after all: start the review with the command above, `--refire`, and file its report. The record of that reason stays in the `reviews` folder. Where the new review finds nothing, `record-clean` refuses to write beside it and names it: delete that record, then run the command again |
| `disposed · …` | `no workflows kit` | the review harness kit, `tools/workflows`, is not installed here, so nothing can read the report's table. It says nothing against the report: install the kit, or run `close` where it is installed |
| anything else but `unfired` or `pending` | `forged` | always: no step writes it |

To repair a `forged` one, set the field back with `--deploy field <sha> review unfired` and run the walk again. If a review
is placed, that starts one.

On exit 3 the last line holds what the review needs, as JSON: the range from `base` to `head`, the folder for the report,
and `lenses`, the questions it asks. Pass `base`, `head`, `kind` and `reviewDir` to the review harness, with the values
the line above it prints. After `fired already`, that last line can instead say why this machine cannot tell the range: only the
machine that landed the commit knows it. The report goes to `memory/builds/<slug>/reviews/`.

When the report is there, file what it found:

<!-- run: no — writes a ref on the remote and requests on this machine, and carries placeholders the shell reads as redirects -->
```bash
python tools/loop/deploy_items.py dispose-landing <sha> <report> --root <root>
```

`<report>` and `<root>` are the values of `report` and `root` in what the review harness returned, each in quotes. Run the
command in the repository that landed the commit: the findings are filed there. Where the review ran in another worktree, and its
report stands only there, the command copies the report to the same path here, prints
`dispose — <sha> · copied from the tree the review ran in · <path>`, and goes on.

Each confirmed finding becomes one patch request. Then `review` reads `disposed`, and the build can close. The requests need no
approval of yours, but only once `review` reads that: until then, and for any finding the report does not confirm, none
[ratifies](runtime.md#the-intake-record-each-prompt-you-type-redacted-and-capped). Running it again files nothing. <!-- usage: script:tools/loop/deploy_items.py#dispose-landing 7feb745d -->
These reports are refused, exit 2, and `review` stays as it was:

- one that does not have exactly one `## Verdict:` line, or whose line says anything but `CLEAN`, `CLEAN WITH FIXES` or
  `BLOCKED`
- one that has no table under `## Appendix — every finding`, where the report itself says that something was found. That is one whose
  verdict is `CLEAN WITH FIXES` or `BLOCKED`, and one that says `CLEAN` beside a `review-shape` line of `confirmed=2`, or of any
  value but 0, `-` among them. The line reads `dispose — <sha> · no appendix under <verdict>`. The table was lost on the way, so bring
  it back from the review's own findings, or review the landing again. Do not change the verdict or the number to fit. A `CLEAN`
  report with no table is accepted where that line says `confirmed=0`, or where there is no such line
- one whose table has a head and no finding under it, whatever the verdict. The line reads `dispose — <sha> · table holds no row`. A
  review that found nothing writes no table at all, so the findings were lost on the way: bring them back from the review's own
  findings, or review the landing again
- one that says `CLEAN WITH FIXES` or `BLOCKED`, and whose table lists refuted findings alone. The line reads
  `dispose — <sha> · no confirmed row under <verdict>`. The confirmed ones were lost in the same way, so bring them back in the same
  way. Do not change the verdict to fit. A `CLEAN` report over refuted findings is accepted
- one whose table under `## Appendix — every finding` does not read: it has no `id`, `lens`, `ref` or `verdict` column, a row has
  more or fewer cells than the head, or a confirmed finding has no id of its own. Or a row stands below the end of the table: a
  blank line or a line of text cuts the table in two, or something else with bars follows it. The line says which, and the number of
  the line where a row is out of place. Take out what cuts the table, or bring the table back from the review's own findings.
  Where the line says `the appendix has no separator line`, the line of dashes under the head is gone. Put it back only if no finding
  went with it: compare the table with the review's own findings first
- one whose table lists a finding whose `verdict` cell reads anything but `confirmed` or `refuted`. The line reads
  `dispose — <sha> · <n> finding(s) not adjudicated`, and `<n>` is how many there are. `uncertain` says that the reviewer could not
  tell, and `unverified` that nobody judged the finding, so the review is not finished: review the landing again. Do not write a
  verdict in yourself. Another word, such as `Confirmed`, came in when the table was copied: bring the table back from the review's own
  findings
- one whose table confirms more or fewer findings than the `review-shape` line above it says, in `confirmed=<n>`. The line reads
  `dispose — <sha> · <rows> row(s) against confirmed=<n>`. The review wrote that line when it counted, and copied the table after it,
  so a row was lost or added on the way. Bring the table back from the review's own findings, or review the landing again. Do not
  change the number to fit. A report with no such line, or one that says `confirmed=-`, is counted by its table alone
- one that is not directly in the build's `reviews` folder, or whose name does not end in `.md`. The line reads
  `dispose — <sha> · report outside reviews · <path>` and names the folder. The file is not opened
- one whose full path is not inside `<root>`. The line reads `dispose — <sha> · report outside <root> · <report>`. Copy both values
  from the same return. Without `--root`, the tree you run the command in is taken
- one that is neither in this tree nor in `<root>`. The line reads `dispose — <sha> · report not in this tree · <path>`. If the review
  ran in another worktree, name it with `--root`
- one that is in this tree and in `<root>`, where the two files are not the same. The line reads
  `dispose — <sha> · report differs in this tree · <path>`, and nothing is copied. Keep the one that the review wrote, at that path in
  both, then run the command again
- one whose first line does not start with `**Serves:** diff-review`, such as the audit of a spec. The line reads
  `dispose — <sha> · report carries no diff-review binding`. Name the report of the review of this landing
- one whose opening, below the first line and above the `## Verdict:` line, does not state the range of this landing as
  `<base>...<head>`, or states another range too. Both are commit ids of at least seven digits, the ones that `--deploy review`
  prints, and the words around them are yours to choose. The line reads `dispose — <sha> · report states <base>...<head>`, the
  range it found, with `none` in its place where it found no range and `ambiguous` where it found more than one. The range is what
  ties the report to this landing, so it comes from the review: `dispose-landing` never writes it for you
- one whose range has a commit id at one end and a name at the other, such as `<base>...HEAD` or `main...<head>`. The line reads
  `dispose — <sha> · range unreadable · symbolic end`. A name moves, so no machine can compare it. If the review wrote down which
  commit the name stood for, put that commit id in its place and run the command again. If it did not, review the landing again with
  the `base` and `head` that `--deploy review` prints
- one whose range this machine cannot check, because it did not land the commit. Run it on the machine that did
- any report where the review harness kit is not installed: the line reads `dispose — <sha> · no workflows kit`. Install the
  kit, or run it where the kit is installed
- any report the kit's reader failed on, or whose landing the kit's `review_pin.py` failed on: the line says `dead probe` and
  why. Nothing is wrong with the report. Repair what the line names and run it again. `close` prints the same words, exit 2

You can also give the path from the root of the repository: `memory/builds/<slug>/reviews/<file>.md`. Then `--root` is
not needed for a report that is in this tree. `review` holds the path in that form, whichever one you gave.

**When the review found nothing, there is no report.** The review harness writes a report only where a finding stands. Where
nobody raised one, or each one was refuted, it returns `report: null`. Save what it returned as a JSON file, anywhere outside the
repository, and run this in place of `dispose-landing`:

<!-- run: no — writes a record in this tree and a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
python tools/loop/deploy_items.py record-clean <sha> <return.json>
```

It writes the record for you, `memory/builds/<slug>/reviews/<date>-review-<unit>-landing-<sha>.md`, with the verdict `CLEAN` and the
table of the refuted findings where there were any. Then it files that record as `dispose-landing` does, and `review` reads
`disposed · 0 finding(s) · <record>`. <!-- usage: script:tools/loop/deploy_items.py#record-clean 499d4545 -->

| It prints | Exit | What it means |
|---|---|---|
| `record-clean — <sha> · <record>`, then `dispose — <sha> · disposed · 0 finding(s) · <record>` | 0 | the clean review is on record |
| `record-clean — <sha> · disposed · …` | 0 | the review of this landing was finished before. Nothing changed |
| `landing review — <sha> · deferred-platform · <names>` | 3 | a part of the review never came back, and `<names>` says which, or `-` where the return does not. That is no result: no record is written, and `review` stays as it was |
| `record-clean — <sha> · not a clean return · report` | 2 | the review wrote a report. File it with `dispose-landing <sha> <report> --root <root>` |
| `record-clean — <sha> · not a clean return · exit`, or `· pending` | 2 | the review did not say that it finished, or it names a part that did not. Run the review again |
| `record-clean — <sha> · not a clean return · confirmed` | 2 | the review found something and wrote no report, or the return does not say how much it found. Run the review again, so that the findings are written down |
| `record-clean — <sha> · not a clean return · unverified`, or `· uncertain` | 2 | nobody judged some of the findings. Run the review again |
| `record-clean — <sha> · not a clean return · blockers` | 2 | the return counts blockers, so the review wrote a report. File that report with `dispose-landing` |
| `record-clean — <sha> · no workflows kit` | 2 | the review harness kit, `tools/workflows`, is not installed here, so nothing can tell the range of the landing. Install the kit, or run the command where it is installed |
| `record-clean — <sha> · not a clean return · shape` | 2 | the return is not of a review of code, for example it is of the audit of a spec. Save the return of the review of this landing |
| `record-clean — <sha> · not a clean return · note`, `· round` or `· appendix` | 2 | the file is not what the review harness returned, or not all of it. Save the whole return. If you did, the review did not end in a way this command knows: run it again |
| `record-clean — <sha> · not a clean return · key` | 2 | the return is of a review of other commits, for example of an earlier landing, or it does not say which commits. Give the command the return of the review of this landing. If you did, run that review again with the arguments that `review` prints |
| `record-clean — <sha> · unpinned · <why>`, or `· pin refused · <why>` | 2 | this machine cannot tell where the range of the landing starts, and `<why>` says why. Most often another machine landed the commit. The return may be sound: run the command on the machine that landed it |
| `deploy.record-clean — refused · <why>` | 2 | the file does not read, the script that tells the range of the landing did not answer, or another record of this landing is there already. The line says which. Where it names two records or more, keep the one that stands, delete the others and run the command again |

**A review that deferred is not a clean one.** The harness returns `exit: "deferred-platform"` where one of its agents died or hit a
usage limit, with `report: null` as a clean review has. `close` keeps waiting on it. Run the review again with the same arguments,
save the new return, and run `record-clean` on that one.

The command goes by what the return says. The return names the commits that were reviewed, so the clean return of an earlier landing is
refused. Nothing in the file proves that the harness wrote it: save what the harness returned, and change nothing in it.

A return that is refused leaves no record, and neither does a command whose last step failed: it takes the record away again and `review`
is still `pending`. One can stay where the run was stopped, or where the remote did not say how that step ended. In each case run the
same command again: it takes a record that is there and writes no second one.

**When nobody can finish the review.** An agent of the review may die each time, or the review may never be run again. Then a person can
end it, and says why:

<!-- run: no — writes a record in this tree, a request on this machine and a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
python tools/loop/deploy_items.py dispose-with-reason <sha> --reason "<why the review ends here>"
```

It writes the record for you, `memory/builds/<slug>/reviews/<date>-review-<unit>-landing-<sha>.md`, with the verdict `BLOCKED` and your
reason as its one finding. Where the landing record names a folder outside the build's reviews it writes nothing. Then it files that
record as `dispose-landing` does: the reason becomes one patch request, so the landing is looked at later, and `review` reads `disposed · 1 finding(s) · <record>`.
<!-- usage: script:tools/loop/deploy_items.py#dispose-with-reason e7ced53c -->

| It prints | Exit | What it means |
|---|---|---|
| `dispose-with-reason — <sha> · <record>`, then `dispose — <sha> · disposed · 1 finding(s) · <record>` | 0 | your reason is on record, and the build can close |
| `dispose-with-reason — <sha> · disposed · …` | 0 | the review of this landing was finished before. Nothing changed |
| `dispose-with-reason — <sha> · no range · <class> · <why>`, then the two lines above | 0 | this machine finds no range of commits for the landing. Your reason is on record without one, and only a machine that finds none for the same `<class>` accepts it. If another machine landed the commit, run it there first |
| `dispose-with-reason — <sha> · no workflows kit` | 2 | the review harness kit, `tools/workflows`, is not installed here. Install the kit, or run the command where it is installed |
| `deploy.dispose-with-reason — refused · <why>` | 2 | the reason is empty or `-`, the range could not be read, as in a shallow clone, or another record of this landing is there already. The line says which. Where it names two records or more, keep the one that stands, delete the others and run the command again |

Nothing is left behind where the exit is 2, except as `record-clean` may leave a record, above, and the same command again takes it. The
record says only what you typed. Nobody checks it, so use this when no review can be had, and never to pass by one that found something.

You do not commit the report, or the record. `unlease` commits it and lands it with the other records of the build.

Each of the three also closes the wait on the review, and so does `--deploy review` once the review is finished. If you get
`landing-review-stalled` for a review that reads `disposed`, run any of them once more.

After `dispose-landing`, `record-clean` or `dispose-with-reason`, run the walk again with `--deploy run <slug> <sha>`. It passes the finished review
and goes on to `close`. A review starts once for each landing. Only a crash between the start and the write of `pending` starts
it twice.

### Wait for a release before the close

By default a build closes once its commit has landed. If your project also runs somewhere, a build can wait until
[a release](release.md) has put its commit there and checked it:

```toml
[build]
closes = "after-release-verifies"
```

Three keys decide what the wait does. Each build keeps the value of `build.closes` that stood when its landing was recorded, so a later
change moves only the landings after it.

| Key | Default | What it does |
|---|---|---|
| `build.closes` | `at-landing` | when the build closes. `after-release-verifies` waits for a release |
| `build.release-hold` | `close-only` | what waits meanwhile. `close-only` ends the build's leases and mail at once, and keeps back only the record that it is over. `whole-close` keeps the leases too, so the walk stops at `released`, exit 3, until the release has ended |
| `build.release-ceiling` | 72 | how many hours pass before you are asked, counted from the landing record |

You do nothing while it waits. The node tick looks at each period, on any machine. It closes the build when a release of the landed
commit, or of a later commit that contains it, has verified. Under `whole-close` the session that holds the build runs the walk again
instead.

**When you are asked.** You get one owner item of the kind `release-hold`, either once the hours are over, or as soon as a release of
that commit ended without a verified check. It has two answers:

| Answer | What happens |
|---|---|
| `keep-waiting`, recommended | the hours start again from your answer. You are asked again when they are over, or when another release ends badly. The third such answer [parks the wait](#the-third-keep-waiting) |
| `close-unreleased` | the build closes at the next tick without a release. Its last record says `release-outcome=close-unreleased` |

Give it as you answer any
[owner item](runtime.md#owner-items-a-deadline-on-every-question-left-to-you-and-the-push-while-you-are-away). If you do not answer,
`keep-waiting` is taken for you after `run.owner-deadline` hours, unless `run.on-owner-silence` says otherwise.

| `--deploy released` prints | Exit | What it means |
|---|---|---|
| `released — <sha> · pass · at-landing` | 0 | the build waits for no release |
| `released — <sha> · pass · verified` or `· pass · close-unreleased` | 0 | the wait is over, and the build can close |
| `released — waiting · close held · <sha>` | 0 | the walk goes on and the close waits |
| `released — <sha> · parked at the third keep-waiting answer` | as the line below it | nobody is asked any more. See [The third keep-waiting](#the-third-keep-waiting) |
| `released — waiting · whole-close held · <sha>` | 3 | the walk stops here and the build keeps its leases |
| `released — <sha> · pass · policy-file.on-missing-expansion: fallback-reported · …` | 0 | no release can come, because no environment is listed or the `integrations` kit is not installed. The build closes without one, and the line says which |
| `deploy.released — refused · policy-file.on-missing-expansion: refuse · …` | 2 | the same, and your policy does not let that pass. List an environment, or change one of the two keys |
| `deploy.released — refused · <why>` | 2 | the remote or a record did not read. Run it again |

Every answer is a commit on the ref `refs/gov/release-hold/<slug>/<sha>`, so it outlives the build's mail.
`git log refs/gov/remote/release-hold/<slug>/<sha>` shows them after a read.

#### The third keep-waiting

You can answer `keep-waiting` twice and the wait starts again. The third time the wait is parked. An answer that was taken for you
because you were silent counts too. No clock runs any more and you get no more items. The build stays landed and not closed.

A release of that commit, or of a later one, that verifies still ends it: run `--deploy close <slug> <sha>` then. To close the build
without a release, type this at a terminal of your own:

```bash
python tools/loop/deploy_items.py hold-close <slug> <sha>
```

<!-- usage: script:tools/loop/deploy_items.py#hold-close f52b75df -->
It writes `close-unreleased` down as your word and moves the build on to its close. An agent has no such terminal, so for it the command
ends with `deploy.hold-close — refused`, exit 2. So does a wait that is not parked: answer its owner item instead.

### When the close waits

`close` prints `close — <slug> · held · <condition> · <why>` and names the first condition that does not hold:

| Condition | What it needs |
|---|---|
| `check_unleased` | the build's leases have ended and its mail is copied and deleted, or `unlease` handed the build over. Run `--deploy unlease`. `dead probe` means that the remote did not answer, or that the lease's record is broken. `forged · handover-epoch` means that the record names a hand-over that the lease's history does not hold. Run `--deploy unlease` again: where the lease was handed over, it writes the epoch that the history holds. `git log refs/gov/remote/landing/<sha>` shows who wrote the other one |
| `check_released` | the release your build waits for has verified, or you answered `close-unreleased`. `after-release-verifies` means that it still waits: see [Wait for a release before the close](#wait-for-a-release-before-the-close). `parked at the third keep-waiting answer` means that it no longer asks you: see [The third keep-waiting](#the-third-keep-waiting) |
| `check_core_settled` | the full bar on the landed commit was green, or [its red is settled](#when-a-red-is-settled) |
| `check_landing_review` | the landing's review is finished, or your policy asked for none. `unfired` means that no review was started and nothing says that none is needed: run the walk again. `pending` means that a review was started and its report is not filed yet. `forged` means that `review` says so and nothing bears it out, and a word after it, `path`, `verdict`, `count` or `landing`, names what is wrong with the report. `unpinned` or `pin refused` means that this machine cannot tell the landing's range: run `close` on the machine that landed it. `range unreadable` means that the report states a range with a name in it, such as `HEAD`, which no machine can compare. `no workflows kit` means that the kit which reads the report is not installed here. See [Review a landing](#review-a-landing) |
| `test_late_records_lease` | the lander would let the record by. The line above it, `late-records — <slug> · refused · <why>`, says why not. `dead probe` means that the lease, or the landings, could not be read: run `close` again. See [Land the records of a landed build](landing.md#land-the-records-of-a-landed-build) |

On a red with a filed patch, the build waits by itself. Each new answer of a bar on any landed commit asks `close` again,
so the patch's green closes the build. If that close fails, because the remote did not answer or another landing held the ticket, the
next tick tries it again until it lands. After `flow.wait-ceiling` hours, counted from the landing record, you get one owner
item. To end the wait, write the exception above or raise that key, then run `--deploy close <slug> <sha>`.

**A close that comes later lands by itself.** The build's leases have ended or been handed over by then, so `close` does not use your tree. It
makes a worktree of the default branch at `.git/gov/close-wake/<slug>`, on a branch `records/<slug>`, records the close
there, lands it with your lander and removes both again.

| It prints | Exit | Then |
|---|---|---|
| `records — held · landing turn` or `· landing queue` | 3 | another landing is ahead. Run the same command again later |
| `records — held · the lander's <step> exited <n>` | 3 | repair what the lines above it name, then run it again |
| `records — held · the default branch did not read` | 3 | the remote did not answer. Run it again |
| `records — held · another close of <slug> on this node holds <path>` | 3 | wait for that one |
| `records — not landed · <path> stands and is no late landing's of <slug>` | 2 | something else is at that path. Move it, then run it again |
| `records — not landed · the branch records/<slug> stands with no worktree` | 2 | rename or delete that branch, then run it again |
| `records — not landed · no worktree at <path>` | 2 | git could not make the worktree, and the line says why, such as a full disk |

`--close` is another command. It runs before the push and checks that the build is finished. `--deploy close` runs after the
push and records that the build is over.

With `RUN_CLAIMS` off there is no lease to end: the last form prints `deploy — dark: RUN_CLAIMS is off` and does nothing.

## When a landing needs more work: the shared budget

A landing can cost more work after its build is over. Its full bar turns red and a patch build repairs it, that patch can need a
patch of its own, or its release fails and is tried again. All of that draws on one budget: the rework budget of the build it began
with, the root. So a landing cannot be repaired without end. The size of that budget is `flow.rework-budget`: see
[How much rework a build may do](loop.md#how-much-rework-a-build-may-do).

**What draws.** Each repeated act of a patch build draws once: a review round after the first, a unit sent out again, a move back. A
patch of a patch draws on the root too, and never on the patch between.

**Where the row is.** On the root's build lease on the remote, `refs/gov/leases/<root>/build`, and in no file. See what is left, and
then the draws themselves:

```bash
python tools/loop/budget.py state --build <root>
git log --first-parent --format=%B refs/gov/remote/leases/<root>/build
```

`state` prints `open <spent>/<total>`, or `spent` once nothing is left. It reads this machine's copy of the lease, so it can miss a draw
another machine has just made. The draw itself never does.

**Why a closed build's lease is taken and given back.** A build that is over leaves a lease that nobody can take, its tombstone. A draw is
the one exception. It takes the lease, counts the draws on it, and writes its own row as the record that ends the lease again. Two patches
that draw at once therefore go one after the other, and the second counts the first one's row. If the budget had room for one, the
second is told `exhausted`. A build that closed before leases existed has no tombstone, and its first draw makes it.

You type none of this: the driver draws where a review round or a dispatch repeats. This is what a draw prints:

| It prints | Exit | What it means |
|---|---|---|
| `loop: budget · drawn · draw · patch:<slug> · <item> · <spent>/<total>` | 0 | the draw is on the root's lease |
| `loop: budget · exhausted · <root> · <spent>/<total> · flow.on-exhausted` | 3 | nothing is left. Raise `flow.rework-budget`, or let the patch build end as `flow.on-exhausted` says |
| `loop: budget · contention · <root> · <why>` | 4 | nothing is drawn. Another draw has the lease, or the root is not over yet: its run still holds it, paused it, or left units for another run. Run it again later. A red on the full bar comes before the build's leases end, so a patch that starts at once can meet this: `--deploy unlease` on the root ends it |
| `loop: budget · refused · <why>` | 2 | the remote did not answer, or `no-root`: the default branch holds no build of that name |

### One red, one patch

A red files one patch, however many machines see it. Its request says `default-branch-red <sha>` and nothing more, so every filing of
it has one key, and the patch build has one name made from that key: a letter for the node of the build that landed, `Patch`, and twelve
letters, such as `dPatchgahbicjdkelf`. `python tools/loop/placement.py record --request <key>` prints it as `slug: <name>`, and <!-- usage: script:tools/loop/placement.py#record 59fed441 -->
`--entry-claim` takes no other.

The first run to claim that name builds the patch. Every later one, a scheduled job among them, reads
`patch — already filed · <name>`, exit 0, and draws nothing. Leave the patch to the run that holds it.

### If a draw was killed

A draw killed between taking the lease and giving it back leaves the lease held. No other session can draw on that root until the lease reads stale,
which is `leases.expiry-hours` after your machine first saw it held. The next draw then ends it. The killed session need not wait: its own next draw
ends it at once. The killed draw itself counts for nothing.

## Fill in a field

The steps after a landing do this for you. By hand:

<!-- run: no — writes a ref on the remote, and carries placeholders the shell reads as redirects -->
```bash
bash tools/unattended/unattended.sh --deploy field <sha> <key> <text>
```

Only `core`, `patch-key`, `distill`, `review` and `carries` can be set. `handover-epoch` is written by `--deploy unlease` and
`record-epoch` by `--deploy record`, and this command refuses both, exit 2. Two machines may write at once: the one that
loses reads the record again and applies its field on top, up to three times, so no value is lost. Each write is one more
commit on the ref, and `git log refs/gov/remote/landing/<sha>` shows them after a read.

| Exit | What it means |
|---|---|
| 0 | set, or it held that value already |
| 1 | there is no record to change |
| 2 | the field cannot be set, or the remote did not answer |
| 3 | the record is refused, or three writes in a row were lost |

## What it does not check

- `core` and `review` can be written by anyone who may push. Before you act on one, check it at its source. The source
  of `core`, `refs/gov/core-verdict/<sha>`, can be written by them too.
- `close` checks that the report of a finished review is there, states a verdict and the range of this landing, and confirms as
  many findings as `review` counts, and as its own `review-shape` line says where it has one. It does not check that anyone read
  the change.
- With `GATE_POST_MERGE=ci`, a CI run that never answers reads `running` for as long as you ask.
- `close` takes the record that a release ended as it stands. Anyone who may push can write that record, and an answer on a wait for a
  release too.
- A message sent to the build's mail while `unlease` runs stops it, exit 2. Run it again.
- `close` checks `handover-epoch` against the history of the build's lease. Anyone who may push can write that history too.
- A landing you push without a build name leaves no record.
