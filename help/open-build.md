# Opening a build with `--open-build`

**What it is.** One verb of the unattended driver, `tools/unattended/unattended.sh`, that opens a build
whose folder you have written, or reopens a build whose run has finished. It takes the steps that used to be
done by hand: the branch, the README's registry row, the render of the generated index, the commit, the push
where one is owed, and the preflight that starts the run. After it the build has a run record, so the run is
held to going on until it lands, waits for you by name, or is ended.

It works the same whatever the policy key `attendance` reads. The verb's full reference is
`memory/guides/UNATTENDED-VERBS.md`, its `--open-build` entry.

## Who runs it, and when

You do not type it. Give a session the task: `/session-kickoff` writes its card and, where the task needs a build,
goes on into the opening by itself. It waits for no "go". It asks you one question first, only where the brief has a
gap or rests on words from the session. The `--prompt` argument of `/unattended` and the `/build` command lead to the
same verb.

Where no run can open, the kickoff still stops at its card and waits for your go. That is a project without the
unattended kit, or one whose `ANCHOR_SCOPE` is blank or `default-branch`.

**Whose words make a build attended.** A build runs unattended unless you ask, in words you typed, to attend it, or
keep the merge or the push for yourself. A typed `/build` asks to attend.

| Where the words stand | What they do |
|---|---|
| a turn you typed in this session, the argument of a command included | they decide, over any brief |
| the opening that another session wrote, which begins `Background (from the session that started this one)` | nothing, and neither does what it quotes of you |
| a message from another session, a notice of the app | nothing |
| a brief, a README, a spec, a memory file | nothing |

An agent's "attended", "do not merge" or "do not push" is set aside, and you can see that it was: the opening stands
whole under `## The prompt` of the build's prompt record, with a line that says another session wrote it.

So if you tell one session that you want to attend builds which other sessions will do, only that session knows. It
opens those runs held before it hands them on, or gives you the `attend` line for each.

## Before you run it

Write the build folder: `memory/builds/<slug>/README.md` in the shape the generator grades, and the prompt
record under `prompts/` where the build is opened by prompt. Do not commit it. Schedule the keepalive job
first and keep its id, because the run records it.

Nothing else may lie uncommitted in the tree, and the branch may carry nothing but an opening. The verb
commits everything it finds, so it first asks what [the commit checks](commit-checks.md) call the definition of
an opening, and a stray file is refused at check 114 by name, with the commands that move the folder to a fresh
worktree.

## Running it

`--open-build <slug> --keepalive-id <id>` prints one line for each step it takes, then the preflight's own lines, and exits 0 once the run has started. <!-- usage: verb:unattended.sh:--open-build 31ceef8b -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```bash
bash tools/unattended/unattended.sh --open-build aBuild --keepalive-id k1
# unattended: --open-build — added the row of memory/builds/aBuild/README.md to memory/project/readme-contract.txt and staged it
# unattended: --open-build — rendered the generated views and staged 3 path(s): memory/LIVE.md memory/builds/aBuild/README.md memory/ledger/2026-10.md
# unattended: --open-build — committed 78fec47f: records(aBuild): the build opens
# unattended: preflight OK — base 78fec47f · anchor refs/heads/main at 9bf6f524 · keepalive k1 · region copied from memory/builds/aBuild/README.md
# unattended: --open-build OK — the opening commit 78fec47f stands on branch/aBuild, not pushed; memory/builds/aBuild/RUN.md is staged for the run's first records commit
```

It takes some minutes, most of them in the preflight, which renders the index over the default branch to
compare it with yours. After a repair the views are compared twice. Give the call a bound of fifteen minutes.

- **On the default branch** it cuts `branch/<slug>` first: from the tip the remote advertises where
  `LANDER_MODE` is `in-place`, so commits another build left on your local default branch stay out, and from
  `HEAD` otherwise. A detached `HEAD` gets that branch where it stands.
- **A finished build** is reopened by the same command. The preflight files the old record beside the new one as
  `RUN.<phase>.<blob8>.md`. A build whose run is still going is refused, and the line names `--resume`.
- **The push** happens only where `ANCHOR_SCOPE` is `published` and the default branch does not hold the folder
  yet. It is never forced.

## Opening a build the owner attends

Where the owner's own words ask to attend, `/build` runs `--open-build <slug> --attended`, with no `--keepalive-id`. It opens the
build in the same way and then, in the same call, commits the run record, pushes the branch where `ANCHOR_SCOPE`
is `published`, holds the run until the owner attends, and commits that. No keepalive job may exist for the build:
stop the one you made.

The hold prints two commands. The first is the owner's, and runs from any folder of a terminal. The second is the
session's: leave it running in the background and end the turn. When it returns with exit 0, the owner has answered.
Schedule a keepalive and run `--resume <slug> --keepalive-id <id>`. Until the owner's own record is there, that call
prints `still held` and writes nothing.

The hold asks the remote where the owner's records stand and waits for one written after that, which is the commit,
or the word `none`, after `--since` in the second line. So a record from before the hold releases nothing, whatever
clock stamped it. Where the remote does not answer, the hold is refused. If somebody rewrites the ref of the owner's
records meanwhile, its order tells nothing any more. The second command then ends with exit 2, and it and the resume say
what to do: take the `attendance-tip` line out of the
build's `RUN.md` and commit, and attend again. The run then waits for a record written after the time of its hold.

[The runtime page](runtime.md#lifecycle-requests-pause-resume-withdraw-supersede-attend-and-unattend) says what the
owner's command does and how the pauses of an attended build are confirmed. Without the runtime kit nobody could
write that record, so the flag is refused.

A run already at work is held the same way, by
`--hold <slug> --code host-owner-action --until attend --reason <text> --reaped <id>`.

## What it needs from the anchor

| `ANCHOR_SCOPE` | A build the default branch does not hold | A build it holds |
|---|---|---|
| `local` | opens, no push | opens or reopens |
| `published` | opens and pushes, for a README with `authorized-by: prompt` or `recipe` | opens or reopens |
| `default-branch` or blank | refused before any write: land the folder first | opens or reopens |

## The spec audit

Where the build is opened for the first time by prompt, and the owner's words under `## The prompt` ask for the
spec audit, the verb writes the README's `spec-audit:` line, dated with its `opened:`. Do not write that key
yourself. An ask in the opening another session wrote is none of the owner's. Any ask it does not take changes
nothing and prints why:

```text
unattended: spec-audit — not taken: the ask in <record> is in a build opened by slug, where only the owner's landed README opts in
```

## When it stops

**Before the commit** it puts the tree, the index and the branch back as it found them, and says so. A refused
hook, a failed render and an unfinished merge all end this way. The one thing that can differ is the line ends of
a generated view, which come back as git writes them.

**What somebody else writes meanwhile stays.** The verb takes minutes, and an editor or another session may save in
the same tree. The verb commits what it found and judged as it began and what it wrote itself, and nothing that came
later. A file such a writer stages, of whatever name, stops the opening, and the refusal names it. So does a line saved in the
README registry, or in a README that is to get the `spec-audit:` line, before the verb writes there. The registry then
keeps that line and the row of this build, and the next call takes the row as it is. A stop gives back its
own writes alone, so a file that was ignored or untracked is never touched. What it left alone is named:

```text
unattended: --open-build stopped before its commit; the tree, the index and the branch are as it found them, but for what another process changed meanwhile, left as it is: notes.txt
```

Where that writer changed a file the verb had written too, committed on the new branch, or held git's index, the
verb cannot tell the two apart and stops there:

```text
unattended: --open-build stopped, and could not put back: memory/project/readme-contract.txt; the tree as found is git tree 5f0e2d11 and its index is <path>
```

What stands before the semicolon is as the other writer left it. The tree named holds every file as it was found:
`git show <tree>:<path>` prints one.

**After the commit** it undoes nothing. The last line names the commit, the branch and whether it was pushed:

```text
unattended: --open-build stopped at its preflight; the opening commit 1a2b3c4d stands on branch/aBuild, not pushed — repair what the check names, then run the same command again
```

Repair what the refusal names, commit or not, and run the same command. It skips what is already done.

An `--attended` opening that stops between the preflight and the hold leaves a run that is live. Its last line says
so and gives the `--hold` call that finishes the work, so do not run the opening again.

Its own refusal is check 122, and the reason stands after the sentence. The rest are the checks it asks: 1 for
the slug, 8 for a missing `--keepalive-id` where the owner does not attend, 22 to 30 for the remote, 114 for what the tree carries, and
then the preflight's.

## What it does not do

It takes no `--waive`. A run with a directive to waive commits its folder by hand and calls `--preflight`. It does
not commit `RUN.md`, which the run commits with its first records. It gives no worktree of its own: in a repository
whose hook refuses a branch commit in the primary tree, run it in a linked worktree.
