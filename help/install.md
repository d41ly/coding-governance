# Install the kits, and finish what an install or an update leaves you

One command puts the kits into a repository. A few things only you can answer, and the same command writes those down for you. A
second command runs the ones that are commands.

## Install in one pass

From a gov checkout: <!-- usage: verb:govkit.py:install 062b806a -->

<!-- run: no — a <repo> placeholder, and an install of every kit takes minutes -->
```bash
python tools/govkit/govkit.py install --target <repo> --kits memory-tree,policy,playbook,playbook-render
```

Name the kits you want with `--kits`, or take every kit with `--all`. With neither, you get gov's default set. If a kit needs an
answer, such as a path, the command names it and writes nothing. Give it as `--answer key=value` and run the command again.

Your answers go into `.governance/deploy.toml`, once. Run the command again whenever you like: it reads them from there. To change
one, edit that file. An `--answer` that says something else is refused, and so is one whose key no kit reads, before anything is
written: it would otherwise be lost without a word.

`--answer memory_root=<dir>` puts your memory tree somewhere else than `memory/`. The install writes that into `.memory-tree.conf`
too, where the kit reads it.

Nothing is committed. Look at what was written, then commit it.

**What "one pass" means.** Each kit has a set-up program, and on a new repository some of them stop:

- **It waited for a file that has defaults.** The install writes the file and runs the program again at once. The last lines name each
  such file, `.memory-tree.conf` for one. Read it: the values are yours to change.
- **It waits for something only you have.** That may be a value, a file of your own, or your first commit. The install goes on to the
  next kit and writes this one down.

So the command ends well even on an empty repository, and one file says what is left:
`.governance/outbox/update-attended-install-<id>.md`. It holds:

| In the file | What to do |
|---|---|
| Kits that stopped | each one says in its own words what it waits for. Fill that in |
| Files no install writes | the kit renders them with a command of its own, which the file gives. Run it after your first commit |
| Checks of your merge bar that are red | most read files that no commit holds yet. Commit, run your bar, and look at what is still red |
| Checks that were not added | the check needs a file you do not have. It is added once you have it and update |
| Hooks that are not wired | your harness does not run them, so what they guard is not guarded. Each line says why, for instance that your settings file does not parse, or that you did not take the kit `settings-merge` |

When you have done them, run the install again. It takes up what stood still.

A program that fails for a reason its kit does not name is a real failure: the command lists it and exits 1.

## The last line, and what it asks of you

`install` and `update --write` both end on one line, `outcome: <word>`:

| Word | What it means | What you do |
|---|---|---|
| `applied` | everything ran and nothing is owed | commit |
| `attended` | something waits for you: a step, or a command of your own kits | commit, then [run what was left](#run-what-was-left) |
| `step-failed` | an upgrade step failed. The steps before it stand | fix the cause and run the update again, or [roll back](upgrade-steps.md#rolling-back). Your mailbox holds the same choice |
| `lost-change` | the update took back a change of yours: a line that opens with `lost` names it. `update` exits 3 | read [what a lost change is](overlay-rows.md#reading-the-updates-report), then commit |
| `held-edits` | you had edited a file that gov would have replaced or no longer ships, so it was kept | see [your edits](update-edits.md) |
| `stale-edge` | your overlay pins a gov rule whose meaning changed, and `instructions.stale` is `refuse`. Nothing was written | pin the rule again, then update |
| `no-target` | a harness named in `runtime.harnesses` has no place to install anything to, so nothing was installed for it | nothing, or drop the harness |
| `downgrade-refused` | `--to` is older than your install | to go back on purpose, [roll back](upgrade-steps.md#rolling-back) |

Where two of them are true, the first one decides what comes next and the others follow it: `outcome: attended · also held-edits`.
`lock-reclaimed` only ever stands there. It says that an earlier run had died, and this one took over.

Beside `lost-change` the line can also say `and 1 finding(s) that no word says`, with the finding: read both.

If none of them fits, the line reads `no outcome:` and says why, for instance that a file conflicts, that `--kits` left upgrade
steps waiting, or that [the receipt did not move](update-edits.md#a-file-whose-gov-version-nobody-knows). The exit code is the run's
own either way.

**A hook that could not be wired** is never a clean end. `update --write` and `apply` name it and exit 1, for each harness of
`runtime.harnesses`. Put right what the line says, then run `apply`: it wires each hook your install holds.

## Run what was left

Some commands of your own kits belong to every install or update, and neither runs them. They write into your tree what only you can
answer for:

| After | Command | What it does |
|---|---|---|
| both | the memory-tree kit's `legacy_ledger.py seed --all` | records what your tree holds today, so each check counts only what you add later |
| an install | the charter renderer's `core.py adopt census` | lists the practices your repository already has, for you to [rule on](adopt.md) |
| both | the charter renderer's `core.py adopt declarations` | proposes what you [changed in the kits by hand](adopt.md#6-adopt-declarations) as rows of your own overlay |

One command runs all that waits, from your own terminal: <!-- usage: verb:govkit.py:attend ede1e5f3 -->

<!-- run: no — it runs from a terminal alone, and a <repo> placeholder -->
```bash
python tools/govkit/govkit.py attend --target <repo> --build <slug> --unit <id>
```

Give it the build you opened for the adoption, and that build's unit.

- **Order.** An [upgrade step that waits for you](upgrade-steps.md) goes first, then each open command, then the trust that Codex asks
  for after a hook changed.
- **Only from a terminal.** An agent or a script is refused, and nothing is run.
- **If a step only tells you what to do**, as the [move of your backlog](upgrade-steps.md#your-backlog-from-one-file-a-family-to-one-a-build)
  does, it prints that and stops, `attended`. That is no failure, and no question is raised. Do it, commit, and run the same command again.
- **If one fails**, it stops there. What ran before is recorded. One question waits in your mailbox: run it again, or roll the update
  back. Fix the cause and run the same command: it starts at the one that failed. The same holds if you close the window halfway.
- **It runs gov's own commands and no other.** If someone changed a row of `.governance/install.json` by hand, the command names that
  row, leaves it alone and exits 1.

You can also run each command yourself, as its file under `.governance/outbox/` gives it. The row then stays open in your bar's line
`orders:` until `attend` has run it.
