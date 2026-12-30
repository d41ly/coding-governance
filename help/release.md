# Releasing a landed commit

**What it is.** A build closes when its commit lands. If your project also runs somewhere, a release
takes that commit from the default branch to each of your environments, one after the other, and
checks it in each. A release is off until you list an environment. It needs the `integrations` kit,
and it does not hold up a landing. It holds up a build's close only where you ask for that: see
[Wait for a release before the close](deploy.md#wait-for-a-release-before-the-close).

<!-- usage: entry:integrations -->

A release moves one commit into one environment at a time:

1. It takes the environment's lease, so one node at a time works on it.
2. It picks the newest landed commit whose full bar is green and that the environment has not had.
   In the second environment and later ones, it picks only a commit verified in the one before.
3. It asks for an approval, where you want one.
4. It promotes the commit through your deploy engine.
5. It runs your check against the environment.
6. It writes down how that ended, and hands the lease over.

An older commit that a release passed over is never gone back to. That holds however the last release
there ended: after a failed check or a refused approval, only a later landing moves the environment on.

## Turning it on

You need two adapters: a deploy engine, which puts a commit into an environment, and a verify, which
checks it there. Each is a command and a row in the runtime kit's `points.toml`. One engine ships with
the kit, [`compose-systemd`](#the-compose-systemd-engine), for signed container images. For any other,
and for a verify, the [kit's README](../tools/integrations/README.md) says what yours must do. This
writes the row of a verify, and refuses one that leaves a part out:

<!-- run: no — it appends a row to the point registry of the tree it runs in -->
```bash
python tools/integrations/adapters.py new point.flow.release my-check --kind verify --run '["python", "deploy/check.py"]' --probe '["python", "deploy/check.py", "--ready"]' --witness-source "the health page, by commit" --fallback "no release"
```

<!-- usage: script:tools/integrations/adapters.py#new 62d47420 -->

**This edits a file of the runtime kit.** There is no file of your own for such a row yet, so know what it costs:

- The leg `receipt sync` of your merge bar fails from then on: `points.toml` is no longer the file your install receipt records.
- An update of the kits keeps your row and never writes over it. Where the new release changed the file too, the update merges
  the two, and the leg passes again. Where they do not merge, it leaves the file as it was, writes an order that says how to
  merge it by hand, and fails.
- Look for your row after every update. If it is gone, no release can run: each tick prints `refused` with `no verify adapter
  named my-check is registered`. Run the command above again.

Then name your environments in `.governance/policy.toml`, in the order a commit goes through them:

```toml
[release]
environments = ["staging", "production"]

[release.env.staging]
engine = "my-engine"
verify = "my-check"

[release.env.production]
engine = "my-engine"
verify = "my-check"
production = "true"

[deploy]
promotion = "owner-approves-prod"
```

Land that change. Every setting is read from the default branch, never from your working tree.

An environment's name becomes part of a git ref, so git must accept it as one. `a..b` and `x.lock`
are refused, and so is a name spelled as a day, such as `2026-01-31`.

## When it runs

- When a landed commit's full bar is green, the node that read it starts a release tick. The deploy
  step prints `release slot — 1 runner(s)`. What the tick said is in `release/slot-<sha>.log`, under
  the git common directory.
- Once a day, one more runs when a session opens. It meets a commit whose first tick never ran. One machine of
  those that share your remote runs it, and what it said is in `gov/session-tick.log`, under the git common
  directory. On a day when nobody opens a session, none runs.

[`kits.host`](reference/policy.md#kitshost) says where that daily tick runs. `session-start`, the default, is the
[start of a session](runtime.md#the-tick-of-a-sessions-start). Under `os-scheduler` it is the scheduled task of your
machine. That task holds no session, so it cannot take the lease of the day: the tick prints `not taken` and runs nothing.

You can run one by hand:

<!-- run: no — it promotes into the environments the project lists -->
```bash
python tools/integrations/release.py tick
```

<!-- usage: script:tools/integrations/release.py#tick 76a2b9ec -->

It prints one line per step, `release — <environment> · <what>`:

| Line | Meaning |
|---|---|
| `no environments` | The list is empty, so nothing ran. |
| `nothing` | No commit was ever released here, and none is ready yet: none is green, or the environment before this one has verified none. |
| `nothing · stopped at <sha> · <outcome>` | No commit this environment may take is newer than `<sha>`, whose release here ended as `<outcome>`. [What moves an environment on](#what-moves-an-environment-on) says what each one waits for. |
| `nothing · dead probe · <sha> off this clone's line, ...` | A commit released here is not on the default branch now. Nothing was promoted, and nothing will be until you act. See [below](#when-a-released-commit-is-not-on-the-default-branch). |
| `nothing · dead probe · shallow clone · ...` | This clone holds a part of the history alone. Nothing was promoted. Run `git fetch --unshallow` in it, and the next tick goes on. |
| `nothing · dead probe · <why>`, with any other reason | The remote stopped answering while the release read what was released here. Nothing was promoted. See [below](#when-the-remote-does-not-answer). |
| `skip · halted at <sha>, and no owner answered resume` | A failed check halted the environment. See [below](#what-moves-an-environment-on). |
| `skip · held elsewhere` | Another session holds the environment. After `leases.expiry-hours` with no sign of life, a tick takes it over. |
| `skip · another run of this node works on it` | A tick of this node is still at work there. |
| `picked · <sha> · over <id>` | The commit it will promote, and the deployment it will replace. |
| `red · <sha> · written and not running` | The engine put the commit there and it does not run. It is treated as a failed check: see [below](#when-the-check-fails). |
| `held · ...` | It waits for you. Answer the owner item, and the next tick goes on. |
| `stale · compare-and-swap refused` | Somebody changed the environment first. Nothing was promoted or rolled back, and nothing was recorded. |
| `lease handed back · ...` | That somebody was no release of these kits, for instance you, by hand. The next tick starts again from what runs there now. |
| `refused · ...` | A setting, an adapter or a read is wrong. The line names it, and nothing was changed after it. |

The command exits 0 when it is done or has nothing to do, 2 when it refused or ended on a `dead probe`,
and 3 when it waits.

A release needs the whole history of the default branch, so a shallow clone is a `dead probe`, exit 2. A CI job often
checks out a few commits alone. Give that job a full checkout, or run `git fetch --unshallow` in it first.
A rollback in a shallow clone reads no earlier commit either, so it halts the environment, as for a remote that does not answer.

### When the remote does not answer

A release reads every record from your remote, at every tick. A remote that is down is never read as
"nothing was released here", since that would promote a commit again that had failed. So nothing is
promoted while it is down. There is nothing to repair in the release: the next tick reads again.

The line depends on when the remote went away:

- `refused · the lease of <environment> is not taken: ...`: it was down before the tick began.
- `nothing · dead probe · <why>`: it went down after that. A line before it, `the lease of <environment>
  is not released: ... queued ...`, says that the lease is not handed over yet. This node sends that with
  its next write to the remote. Until then, a tick of any other session prints `skip · held elsewhere`.
- `rollback · dead probe · <why>`: it went down before a rollback. The release then does not know which
  commit was verified last, so it rolls nothing back and halts the environment. The failed commit stays
  there. Look at the environment, then answer the `release-halted` item. If the remote does not take that
  item either, the tick prints `refused`, and the next one raises it. This is for `rollback-and-ask` alone:
  the other two values of `deploy.on-verify-fail` look for no earlier commit.
- `refused · the lease of <environment> is not taken: ... does not declare exactly one remote`: the remote
  is not down. This clone has none, or more than one. A release needs exactly one, under any name. Add
  it, or remove the others, and the next tick goes on.

### When a released commit is not on the default branch

A clone that is only behind is no trouble. Every tick reads the default branch as your remote has it now,
so you never need to pull before a release.

The line `<sha> off this clone's line` means something else: a commit released into this environment is not
one of the default branch's own commits any more. The branch was rewritten, for instance by a force push,
or somebody recorded a release of a commit from another branch. A commit that reached the branch only
inside a merge counts as not on it too.

The environment may still run that commit, and nothing says whether it is newer than the commits on the
branch. So nothing is promoted there, and a rollback halts the environment, whatever else was released in
it. Your other environments go on. The next tick does not clear this by itself. Look at what the
environment runs, then do one of these:

- **Put the commit back on the default branch**, where the rewrite was a mistake. The next tick goes on from
  that commit.
- **Delete the record of that release**, where the commit is gone for good. The line names the ref:

<!-- run: no — it deletes a ref on a remote, and carries placeholders the shell reads as redirects -->
```bash
git push origin --delete refs/gov/release/<sha>/<environment>
```

After that, the release knows nothing of that commit in that environment. The next tick takes the newest
landing that is ready and promotes it over whatever runs there. That holds after a release that ended
`halted` too, even if you never answered its item.

Where the line says `and 2 more like it`, there are more such records, and each tick names one. This lists
every release of the environment, those on the branch among them:

<!-- run: no — it asks a remote, and the scratch repository has none -->
```bash
git ls-remote origin "refs/gov/release/*/staging"
```

With many of them, you can instead list the environment under a new name, which starts with no records.

## The settings

| Key | What it decides |
|---|---|
| `release.environments` | Your environments, in order. An empty list runs no release. |
| `release.env.<environment>.engine` | The deploy engine's name in `points.toml`. |
| `release.env.<environment>.verify` | The verify's name in `points.toml`. |
| `release.env.<environment>.production` | `true` marks it as production. |
| `deploy.promotion` | `auto-on-green` asks nobody. `owner-approves-prod` asks you before a production environment. `owner-approves-each` asks before every one. |
| `deploy.runs` | `landing-node` lets a node's tick run the release. `adopter-ci` leaves it to a job of your own, which adds `--ci` to the tick. `operator` asks a person to run the engine. |
| `deploy.on-verify-fail` | What a failed check does. See below. |

**What silence means.** Each owner item recommends the answer that changes nothing in the
environment. If you do not answer in time and `run.on-owner-silence` is `apply-recommendation`, an
approval is refused, and the commit is recorded as `held`.

**An engine that cannot compare and swap** says so in its row, `cas = "none"`. It runs only where
`deploy.runs` is `operator`. You deploy by hand and answer `promoted`, and the release then reads the
engine to confirm it.

## The compose-systemd engine

`compose-systemd` runs a signed container image on a host you reach by a command, under docker compose
or systemd. Your CI builds, signs and pushes an image for each commit, tagged by its commit id. Set it as the
environment's `release.env.<environment>.engine`, then give it that environment's values:

| Key | What it holds |
|---|---|
| `release.engine.compose-systemd.<environment>.host-kind` | `compose`, the default, or `systemd`. |
| `release.engine.compose-systemd.<environment>.image` | The image's repository, with no tag. |
| `release.engine.compose-systemd.<environment>.unit` | The compose project's name, or the systemd service's. |
| `release.engine.compose-systemd.<environment>.state-dir` | A directory on the host for the engine's lock and env file. `/var/lib/gov-release` by default. |
| `release.engine.compose-systemd.<environment>.tag` | The image's tag for a commit: `{sha}` is the full id, the default, and `{sha12}` its first twelve digits. |
| `release.engine.compose-systemd.<environment>.transport` | The command that reaches the host, such as `ssh deploy@staging.example`. Empty means this machine. |
| `release.engine.compose-systemd.<environment>.verify-signature` | The command that checks a signature. It must hold `{image}`, which becomes the image and its digest. With no command, nothing is promoted. |
| `release.engine.compose-systemd.<environment>.service` | The compose service whose image is the deployment. Leave it empty where the project has one service. |
| `release.engine.compose-systemd.<environment>.project-dir` | The directory on the host that holds the compose file, for a [first deployment](#the-first-deployment). |

```toml
[release.engine.compose-systemd.staging]
image = "registry.example/team/app"
unit = "app"
transport = "ssh deploy@staging.example"
verify-signature = "cosign verify --key /etc/gov/app.pub {image}"
```

A value holds letters, digits and `_./:@=+-` alone, so a longer command goes into a script of yours.

**Your compose file or unit takes its image from `GOV_IMAGE`.** Write `image: ${GOV_IMAGE}` in the
compose file, or use `$GOV_IMAGE` in the unit's `ExecStart`. The engine sets it to the image and its
digest:

- Under `compose`, in `<state-dir>/<environment>.env`. It brings the project up again from the
  compose files and env files it was last started with.
- Under `systemd`, in `/etc/systemd/system/<unit>.service.d/gov-image.conf`. It then reloads systemd
  and starts the service again.

The node needs `docker` with its `buildx` plugin, which looks up a tag's digest.

### The first deployment

Start nothing by hand. An environment with no deployment has the id `none`, and the first release
goes over that.

- Under `compose`, put the compose file on the host and set `project-dir` to its directory. The engine
  starts the project there, with that directory's `.env`. Later releases read the files from the
  running project and do not use this value. Without it, the first release stops and names the key.
- Under `systemd`, install the unit file on the host. A unit that systemd has not loaded stops the
  release. A `GOV_IMAGE` in the unit's `Environment=` must name an image by its digest, or not be there.
  One that comes from an `EnvironmentFile=` is not seen, and it wins over the engine's.

**A project of two services or more** needs `service`. Without it the engine cannot tell which image is
the deployment, and it stops and names the key. It learns the services from the containers, so where
you left the value out, the first release starts the project, says `swap written`, and asks with a
`release-retry` item. Set the value, land it, and answer `retry`: the next tick finds the commit
there. A name that no container has stops it too.

### When a promotion fails

A promotion that the engine refused or did not answer is tried once more. If that fails too, you get a
`release-retry` item with the answers `retry` and `record-unverified`.

Every such retry costs one draw on the rework budget of the build that landed the commit, its own second
try and each one you order. That budget is
[shared with the patches of that build](deploy.md#when-a-landing-needs-more-work-the-shared-budget), so a
release cannot be tried without end.

| The release prints | What it means |
|---|---|
| `… · retry · <sha> · loop: budget · drawn · …` | the retry is counted, and made now |
| `… · retry · <sha> · loop: budget · exhausted · …` | nothing is left, so nothing is tried and you are asked again. Raise `flow.rework-budget` before you answer `retry`, or answer `record-unverified` |
| `… · retry · <sha> · loop: budget · contention · …` | the build that landed the commit still has its lease, or another draw has it. Nothing is tried. The next tick asks again, so you need do nothing. Under `build.release-hold = "whole-close"` the build keeps its lease until the release ends, so no retry can be made: end the wait with the build's `release-hold` item |

### What it reads

A deployment's id is the digest of the image that runs, asked of docker or systemd each time. Where
nothing runs, the engine still needs an id, to compare and to roll back over. It takes the first of
these that is there:

1. The digest that runs, where the service is active or every container of it runs, all on one image.
2. The digest in the file the engine wrote on the host. This is the deployment that is down, or the
   one that a failed release left on two images.
3. The digest that the stopped containers or the unit still hold.
4. `none`, where docker or systemd answers that there is nothing.

A host that does not answer stops the release, and is never read as `none`. A commit counts as
released only by the first line: one that is configured and down is not there yet, and the next
promotion of it starts it again.

**A restart that fails.** The engine exits 5 and says `swap written · restart failed`, with the last line
docker or systemd printed. The environment has changed, and it may be down. The engine's file stays and
names the new image. The id is then the new image's where the deployment is down, and the old one's
where the old deployment still runs. The release does not try again and asks nobody to: it goes on
[as after a failed check](#when-the-check-fails). A compose file or a unit that does not take its image
from `GOV_IMAGE` ends the same way, and the line says so.

Exit 2 is a refusal, and nothing was swapped. Exit 4 is a host that did not answer, or a lock. With
`swap written` in its line, the new image is on the host and the engine could not tell what runs.

**What `locked` means.** Another promotion holds `<state-dir>/<environment>.lock` on the host, a
directory. The engine never breaks it. A promotion that was killed leaves it there, and every later
one then stops with `locked`. Check on the host that no `docker compose` or `systemctl` command still
runs for that environment, then remove that empty directory. The kill may have come before or after
the restart. The next tick reads which it was, and goes on from there.

**What the comparison does not stop.** The lock binds this engine alone. If you change the host by
hand between its comparison and its swap, nothing stops you, and the next comparison reads what you
did. It reads it while your change runs on one image. A change of yours that is down, or that left the
containers on two images, is not seen.

## What moves an environment on

The last commit released in an environment holds it, whatever the outcome. The next tick takes a later
landing alone: one whose full bar is green and, in the second environment and later ones, that is
verified in the one before. It never offers the same commit again, and never an older one. Where a later
environment does not move, read the line of the one before it first.

The line `nothing · stopped at <sha> · <outcome>` names that last commit. What to do depends on the
outcome:

| Outcome | What it says | What moves the environment on |
|---|---|---|
| `verified` | The commit runs there and passed its check. Nothing is wrong. | The next landing. |
| `held` | You refused its `release-approval` item, or nobody answered in time. The environment runs what it ran before. | The next landing, which raises a `release-approval` item of its own. Answer that one `approve`. The refused commit's item is closed. |
| `rolled-forward` | Its check failed, or it did not run, and it was left there. The environment may be down. | Land the fix. The release filed an ask for it. |
| `rolled-back` | Its check failed, or it did not run, and the last verified commit was put back. | Land the fix. The release filed an ask for it. |
| `unverified` | Nobody confirmed it: its promotion failed, its check gave no answer, or the operator did not deploy it. It may be running there. | The next landing. To see how far this one came, [read its record](#reading-what-happened): a `deployment-id` of `-` means that no promotion was confirmed. |
| `halted` | Its check failed, or it did not run, the environment was halted, and you have since answered `resume`. | Land the fix. |

Until you answer the `release-halted` item with `resume`, the line is `skip · halted at <sha>, and no
owner answered resume`, and a later landing alone does not help. How to answer an item is under
"Answering" in [owner items](runtime.md#owner-items-a-deadline-on-every-question-left-to-you-and-the-push-while-you-are-away).

## When the check fails

`deploy.on-verify-fail` decides what happens. It decides the same way where the engine put a commit there
and it does not run, the line `red · <sha> · written and not running`. No check runs then.

- `roll-forward` leaves the commit there and files an ask for a fix. A commit that does not run leaves
  the environment as the failed restart left it, and maybe down, until a later landing. No owner item
  says so.
- `rollback-and-ask` puts back the last commit that was verified in that environment, checks it, and
  files the ask. With no such commit, as at a first deployment, the environment is halted. So it is where
  that commit does not run either, where that check is not green, where the
  [remote does not answer](#when-the-remote-does-not-answer), and where a released commit is
  [not on the default branch](#when-a-released-commit-is-not-on-the-default-branch).
- `halt-and-alert` changes nothing, files the ask and halts the environment.

An environment that a failed restart halted may be down. Look at the host first.

A halted environment gets no new commit until you answer its `release-halted` item with `resume`.
`keep-halted` is the recommended answer, so silence keeps it halted, and that answer is final. To use
the environment again after it, list it under a new name.

A check can also say that a person or a role must judge its output. The pass then prints `needs
judgment` with the file that holds the output. Answer it with:

<!-- run: no — it needs a pass that waits for a judgment, and carries a placeholder the shell reads as a redirect -->
```bash
python tools/integrations/release.py judge staging <sha> real-failure
```

<!-- usage: script:tools/integrations/release.py#judge bf794987 -->

`real-failure` counts as a failed check. `probe-failure` and `undecided` ask you whether to check
again or to record the commit as `unverified`.

## Reading what happened

<!-- run: no — it needs a released commit, and carries a placeholder the shell reads as a redirect -->
```bash
python tools/integrations/release.py read <sha> staging
```

<!-- usage: script:tools/integrations/release.py#read ba6af291 -->

It prints the record of that commit in that environment: how it ended, the deployment it made, the
one it replaced, and the setting that let it through. A release ends as `verified`, `held`,
`rolled-forward`, `rolled-back`, `halted` or `unverified`. It exits 1 and prints `absent` when there is
no record. It exits 2 and prints `dead probe` when the remote did not answer: there may be a record.

The records are refs on your remote, so every node reads the same ones. Once a commit's release is
over, `refs/gov/release-exit/<sha>` says so.

## What it does not check

- Whether `verify-signature` checks a signature. The engine reads its exit alone.
- Whether your engine compares anything. Its row says how, and a stale promotion is what tests it.
- What changed in an environment between two ticks, by hand or by another tool, until the next one
  reads the current deployment.
- Who wrote a record. Anyone who may push can write one.
