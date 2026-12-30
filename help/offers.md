# Offers: an update of your kits, left on a branch for you

Gov can make the update of your install for you and push it to your own remote, as the branch `gov/update-<release>`. You check
it, finish it and land it as you land any other branch. Gov never pushes to your default branch, and it runs none of your code.

This happens only where your project gave gov a grant for it, and where gov's own
[`deploy.currency`](reference/policy.md#deploycurrency) reads `push-branches`. Without both, gov only
[tells you that you are behind](currency.md#govs-reading-of-its-adopters).

## You found a branch `gov/update-<release>`

Read the one file that tells you what to do. For the release `gov/v2026-11-02.1`:

<!-- run: no — it reads a branch that only an offer makes -->
```bash
git fetch origin
git show origin/gov/update-v2026-11-02.1:.governance/outbox/update-offer-v2026-11-02.1.md
```

It says which of two things the branch is.

**The update.** The branch holds the new files, your install receipt at the new release, and the steps already taken on the way.
Then:

1. Check the branch out.
2. Run each command the file lists, from the root of your repository.
3. Commit what they changed.
4. Land the branch the way you land your own.

The file lists each command that belongs to an update and that gov did not run, because it would start a program of yours:

| In the file | What it is |
|---|---|
| Render again | a kit renders files from your settings. Until you run it, those files are the ones of the release you had |
| Set up | your install gained a kit, and its set-up runs once |
| Wire the hooks | a hook of the kits goes into your harness's settings, or comes out of them |
| Check the kits | each kit's own check |
| Check your settings | whether a setting that a kit needs is filled in |
| Check the files you own | whether your own version of a kit's file still offers what the kits use |

If the update took back a change of yours, such as a check of gov's that you had deleted from your own list, the file has a heading
`Changes of yours that are gone`, with a line for each one. Read it before you land the branch.

If you have rows of your own, the heading `Your own rows, after the update` holds the
[report on them](overlay-rows.md#reading-the-updates-report), less the rows that did not change. Gov works it out from the files of your
branch and runs none of your programs for it. Where it could not, the file says why, and your own render prints the report: its command
is under "Render again".

A line there that begins with `unread` names a kind of rows that gov did not read, and the reader your `namespaces.toml` names for that
kind in its `rows` key. A reader is a program, and gov runs only the ones its own `namespaces.toml` names too. So gov does not run a
reader of your own, and what became of the rows of that kind is not in the file. The update is whole, and nothing is wrong with your
reader. Run the command under "Render again": your own render runs your reader, composes that kind and prints its lines. If you never
wrote a reader, your `namespaces.toml` is older or newer than gov's, and the line goes away once the two agree.

At its end the file gives two commands that [no update runs for you](#what-the-offer-leaves-to-you).

**Orders alone.** Gov could not finish the update: an edit of yours conflicts with it, an upgrade step has to be run by you, or your
install receipt holds [a file whose gov version nobody knows](update-edits.md#a-file-whose-gov-version-nobody-knows), so it would have
stayed at the release you had. The branch then changes none of your kits. The file says what stopped gov and gives the one command that makes the update from
[a gov checkout](upgrade-steps.md). Delete the branch when you have run it.

## What the offer leaves to you

Two programs of your kits belong to every update, and an update runs neither, whoever makes it. They write into your tree what only
you can answer for, so the order file gives each one as a command, with the paths of your own install:

| The hook | What you run | What it does |
|---|---|---|
| `test.seed` | the memory-tree kit's `legacy_ledger.py seed --all` | records what your tree already holds for each check that has no baseline yet, so only what you add later counts. Safe to run again. Commit what it writes |
| `adopt` | the charter renderer's `core.py adopt declarations` | proposes the checks, roles and run settings you added by hand as rows of your overlay, for you to rule on once. See [adopt](adopt.md) |

The second one asks for `--build` and `--unit`: put the build you opened for it and its unit in place of `<slug>` and `<id>`. If your
install does not have the kit a command belongs to, the file says so and gives no command.

If you use Codex and the update changed a hook, the file names one more order, with its command `codex`: Codex skips that hook until
you [trust it again](runtime.md#harness-adapters-capability-tables-runtimeharnesses-and-install-targets).

If gov left orders alone, run the two after your own update. Your merge bar counts the orders that wait in your tree, in
[its line `orders:`](../WIRE-INTO-PROJECT.md#the-orders-update-leaves-under-governanceoutbox).

## Its bar is not a landing's bar

When you land a branch of your own, your merge bar has run on it. On this one nothing has run. Gov checked no kit, started no hook
and asked none of your tests. So a red is likely until you have run what the file lists: a rendered file that is still old fails its
kit's check. Run the list first, then your bar.

## Give gov the grant

A grant is a token that may push `gov/update-*` to your remote and nothing else. A token by itself cannot say that: it may write or
it may not. So the limit is a rule on your remote.

1. Make a token, or a machine user, that may write to the repository.
2. Add a rule on the remote that refuses that user every branch and tag outside `gov/update-*`. On a hosted service this is a
   branch rule or ruleset. On a bare repository of your own it is an `update` hook.
3. Give the token to gov's owner, who [registers](kits.md) your project with the grant `branch-push`.

Gov proves the rule before each release's first offer. It pushes a branch named `gov-probe-<random>`, which your remote has to
refuse. If the push lands, gov removes the branch, offers nothing, and tells its owner `grant wider than declared`. So a
`gov-probe-` branch on your remote means two things went wrong: your rule let it in, and gov could not take it out again. Delete it,
then narrow the grant.

To say how much gov may do with an upgrade step, set [`install.steps`](reference/policy.md#installsteps). Under `offer`, the default,
gov runs each step that needs none of your code. Under `attended` it runs none, and the branch holds orders alone.

## What gov does with your branch

- An offer is made once for each release. A second one finds the branch and leaves it, whatever you committed there. No push is
  forced.
- The update runs in a throwaway clone, with no configuration, credential or hook of gov's machine in reach. If your repository's
  own files name a program, nothing starts it.
- The token goes to git and to nothing else. The process that reads your files never has it.
- If the branch is there and gov did not make it, gov leaves it alone and says so to its owner.

## For gov's owner: make one yourself

The tick that [reads the adopters](currency.md#govs-reading-of-its-adopters) makes the offers. To make one by hand, from a clone of
gov, name the adopter's key and the release: <!-- usage: script:tools/govkit/offer.py#run 7afd6bff -->

<!-- run: no — it pushes to a registered project's own remote -->
```bash
python tools/govkit/offer.py run ab --release gov/v2026-11-02.1
```

```text
kits.offer — ab · gov/v2026-11-02.1 · update · on gov/update-v2026-11-02.1
```

The word after the release is `update`, `order` or `undeliverable`. It exits 0 where the offer is on the adopter's remote, now or
from before, and 1 where there is none. Exit 2 means that the key or the release is not known here, and nothing was asked of anybody.

`undeliverable` puts nothing on the adopter's remote. The line says why. What the adopter has to do is in the `order` line of its
record, on `refs/gov/adopters/<key>`, and you get one [owner item](runtime.md) `offer-undeliverable`. Its answers are `retry` and
`leave`, and neither runs anything: to retry, run the command again. The daily reading also asks again until the offer is made.

Whether a grant is as narrow as it should be: <!-- usage: script:tools/govkit/offer.py#probe 5726f3c3 -->

<!-- run: no — it pushes a probe to a registered project's own remote -->
```bash
python tools/govkit/offer.py probe ab
```

It exits 0 where the remote refused the probe, and 1 where it did not or gave no answer.
