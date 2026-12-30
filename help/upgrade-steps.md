# Upgrade steps and retired kits

**What it is.** An upgrade step is a declared, reversible move of something an installed repository
holds — a conf key, a file — to where gov keeps it now. Each step is one `[[upgrade]]` row: in the
descriptor (`kit.toml`) of the kit that owns the surface, or in `tools/govkit/steps.toml` for a
surface no kit owns. The steps of gov's two entries that no target receives, `govkit` and `lib`, are in that file too, and
every repository owes them. The row names three commands, `up`, `down` and `witness`, the `surfaces` it
moves, and whether it runs the target's own code (`needs-target`). A row may also name one kit more whose
files it reads (`needs-kit`), and is then owed only where that kit is installed too. The commit that introduced a row
is never written in it: it is the first commit on the default branch's first-parent line that holds
the row, and a row the default branch has not landed reads `unlanded`. A kit that leaves gov gets a
`[[retired]]` row in `tools/govkit/registry.toml` naming its `successor`, another kit, or `none`.

## How to use it

- **See every step, in the order they run:**

  <!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
  ```sh
  python tools/govkit/upgrade_steps.py list
  ```

  One line per row: its position, its id, its introducing commit (or `unlanded`) and the file that <!-- usage: script:tools/govkit/upgrade_steps.py#list 0be9734d -->
  declares it, then one line per `[[retired]]` row. Rows that landed in the same commit run with
  `steps.toml` first, then each kit in registry order. A malformed row exits 2 naming its file, row
  and key.
- **See which old homes a step still has to empty:** `python tools/govkit/upgrade_steps.py list
  --window` prints each home a step's `surfaces` names, `open` until that step lands, then `closed by
  <step id>`.
- **Correct a landed step:** add a new step under a new id. A landed row is frozen: the
  `step-rows-frozen` leg, `python tools/govkit/upgrade_steps.py frozen`, fails when a branch edits a <!-- usage: script:tools/govkit/upgrade_steps.py#frozen ae4d6ce6 -->
  landed row's `up`, `down`, `witness`, `resume`, `reverted` or `surfaces`, edits a byte of a
  program a landed row runs, or removes a landed row with no `[[retired]]` row naming it. It does
  not check what a step program imports.

## What a step can reach

A step is gov's code run over your repository, so it runs under one contract, whichever command
starts it:

- **From gov's checkout**, never yours: a relative path in a step names gov's file.
- **A clean environment.** Only the names a process needs to start (`PATH`, `SYSTEMROOT`, `LANG`
  and the like) are copied in, plus `GOV_PYTHON` and `GOV_BASH`, the interpreter and shell overrides
  the resolvers read, so a step resolves the interpreter and the bash gov's gates and hooks resolve
  on the same node; everything else,
  every token and credential variable included, is left out. Home and temp point at a fresh scratch directory that is removed after the step.
- **No git config of yours or the machine's, no hooks, no credentials.** Git reads no system or
  global config and never prompts, and three settings passed through `GIT_CONFIG_COUNT`, which
  outrank your repository's own config, point `core.hooksPath` at an empty directory, set
  `credential.helper` to nothing, and set `protocol.ext.allow` to `never`. A step's `git add` or
  `git mv` fires none of your hooks, and a step can never use the `ext::` transport, whose remote
  URL is a command: whatever your `protocol.allow`, `url.<base>.insteadOf` or `remote.<x>.url`
  says, git itself refuses it inside the step with `transport 'ext' not allowed`. Two settings
  follow from gov's side, `core.autocrlf` and `core.eol`, where they are set where `update` runs:
  so a step hashes and stages a file with the line endings `update` itself would. `GIT_CONFIG_COUNT`
  is therefore 3 plus those that are set, and `protocol.ext.allow` is always the third pair.
- **Python runs isolated (`-I`)**: it ignores `PYTHONPATH` and imports nothing from your tree or
  the working directory.
- **Your repository's own config is read first, and can refuse the step.** Git has no switch that
  drops a repository's config, and a step editing your repository needs it, so before every phase
  gov reads it, `include.path` files included, and refuses the step, spawning nothing, when it
  declares a key git runs as a program or sends as a credential. The check reads the config of
  every repository git can enter from yours, each submodule's included: a `git status` in your
  repository runs a submodule's own filters, so every directory under `modules/` in your
  worktree's own git directory, checked out or not, and every checked-out submodule, nested ones
  too, is read the same way, and a refusal names the submodule's path beside the key. A directory
  under `modules/` counts as a submodule's repository by its shape (a `HEAD` file beside `objects/`
  and `refs/`), so a branch named `config` is never mistaken for one; a submodule repository whose
  config git cannot read refuses the step, naming that config file "or a file it includes" and
  git's exit code, and so does a `.gitmodules` that does not parse, or that is no regular file, a
  directory or a FIFO say, naming it. A linked `.gitmodules` (a symlink, a junction or any other
  reparse point) refuses the step naming it, and is never followed or read. The walk never follows
  a link at `modules/` or under it, a Windows junction included: `modules/` itself linked, a link
  there, a dangling one or one to a file among them, or a directory there that will not list,
  refuses the step naming its path. A `modules/` git never created, in your git directory or in a
  submodule's, is an empty listing, never a refusal:
  a target with no submodules, or whose submodules have none nested, passes with no refusal. A submodule
  repository git will not open, such as one of a newer repository format than the installed git
  knows, refuses the step naming its git directory, though git reads its config with only a
  warning: no step reaches its keys through git. A nested submodule's path is mapped through its parent's
  `.gitmodules` where the parent is checked out, and is its name, marked `by name`, where not. A
  refusal by the walk itself, a link, a `.gitmodules` or a config that does not read, or a
  repository git will not open, reads `the repositories a step could enter from the target
  could not be cleared: <reason>`; only a refused key reads that your config declares it. The check
  reads the submodules of the target's own worktree: in a linked worktree (`git worktree add`)
  that is `.git/worktrees/<name>/modules/`, never the main worktree's `.git/modules/`, which a step
  run in the linked worktree never enters. The refused keys are the class the check names among
  the keys `git help --config` lists: every key whose name says it runs something (a `program`,
  `command`, `cmd`, `editor`, `path`, `driver`, `helper`, `pager`, `tunnel`, `httpd`,
  `smtpServer`, a name ending in `hook` and the like), and
  gov's self-test re-reads that list on every run, so a key a later git adds fails the test until
  gov classifies it. Among them: `filter.<x>.clean`, `smudge` or `process`,
  `core.fsmonitor` set to anything but false, `diff.external`, `diff.<x>.textconv` or `command`,
  `core.sshCommand`, `core.askPass`, `http.extraheader` or `http.<url>.extraheader` (which
  actions/checkout persists), any `credential.<anything>`, `gpg.program` (run by a signed commit),
  `core.editor`, `sequence.editor`, `core.gitProxy`, `remote.<x>.uploadpack` and `receivepack`,
  `hook.<x>.command`, `gc.recentObjectsHook` (run by `gc` and the auto-gc a commit or fetch
  starts), a `submodule.<x>.update` or `alias.<x>` beginning with `!`, and the trailer,
  difftool, mergetool, browser, man, guitool and send-email commands, `imap.tunnel` (run by
  `imap-send`), `instaweb.httpd`, and a `sendemail.smtpServer` that is an absolute path (one
  starting with `/` or a drive letter such as `C:`), which `send-email` runs as a program rather
  than reading as a host name. The send-email keys are `sendemail.ccCmd`, `toCmd`, `headerCmd`,
  `smtpServer` and `sendemail.sendmailCmd`, which `send-email` runs through `sh -c` although
  `git help --config` does not list it, so no listing of git's keys is the whole set.
  Each is refused in its identity form `sendemail.<identity>.<key>` too, such as
  `sendemail.work.ccCmd`, because `send-email` reads a key under the identity before the bare one.
  Credentials are refused too, as a class rather than a list: a `<scheme>://` URL carrying userinfo (a user or password
  before its host) is refused wherever it appears, in any key's value (`remote.<x>.url`,
  `submodule.<name>.url`, `url.<base>.insteadOf`, `http.proxy` and every other) or in a key's own
  name (`url.<base>.insteadOf`, `http.<url>.sslVerify`, `credential.<url>.username`), a dotted
  user name such as `first.last` included. A proxy (`http.proxy`, `http.<url>.proxy`,
  `remote.<x>.proxy`) is refused for a user or password even with no scheme, as in
  `user:pass@proxy:3128`, since git reads one there too; a plain `proxy:3128` is not. The keys that
  hold a secret or a client credential are refused whatever they hold: `http.sslKey`,
  `http.sslCert`, `http.cookieFile`, `http.proxySSLKey` and `http.proxySSLCert`, each in its
  `http.<url>.` form too, `imap.pass`, `gitcvs.dbPass`, `receive.certNonceSeed`, and
  `sendemail.smtpPass`, `sendemail.smtpSSLClientKey` and `sendemail.smtpSSLClientCert`, each in its
  `sendemail.<identity>.` form too; store such a secret in a credential helper instead. gov's
  self-test holds that list to every key `git help --config` names ending in `pass`, `key`, `cert`,
  `cookiefile` or `seed`, and keeps the rest by reason: `user.signingKey` and `http.pinnedPubkey`
  hold a public key, `interactive.singleKey` and `http.sslAutoClientCert` a boolean, and
  `trailer.<x>.key` a trailer's name. An scp-form remote such as `git@host:repo` carries no
  credential and is not refused. One with a password in it, `user:secret@host:repo`, is refused in a key that holds an
  address, and so is a URL whose password holds a raw `/`. Where the text before that `/` is digits, or nothing, it
  reads as a port, so the password is not seen. An ssh-scheme remote with a bare user is not refused either:
  `ssh://git@host/repo` is not refused under `ssh`, `git+ssh` or `ssh+git`, nor is a
  `url.ssh://git@host/.insteadOf` key, since ssh authenticates by key, so the user name is no
  secret. A bare user under any other scheme, `https://user@host/` included, is
  still refused, and so is a password under any scheme. The
  refusal names each key and the file declaring it, with any userinfo in either written as
  `<redacted>`, and never prints a value: a refusal never prints the credential. In a key's own
  name the userinfo is written `<redacted>` from its scheme to the name's last `@`, so a password
  holding a space or a `/`, as in `[http "https://u:se cret@h/"]`, is hidden too. A repository with a filter it relies on, Git LFS's say, in its own
  config or a submodule's, or a local `core.editor` or difftool, has every step refused: remove
  the key for the run, or run the step attended. Nine keys of that shape are not refused: `merge.<driver>.driver`, since a step never
  merges and gov's own checkout declares two; `core.hooksPath`, since the setting gov passes
  outranks it; `core.pager`, since git pages only to a terminal and a step's output is captured;
  `color.pager` and `column.clean`, which run nothing; and `include.path` and
  `includeIf.<condition>.path`, since the files they include are read and graded themselves;
  `advice.ignoredHook`, a switch that runs nothing; and `uploadpack.packObjectsHook`, which git
  honours only from system, global or command-line config, none of which a step sets.

A step that needs your repository's own code or hooks declares `needs-target = true`. The runner
spawns nothing for such a step and reads it `attended`: a person runs it. The `update` walk still
runs its witness, under this same contract, to see whether that person already has. On gov's own
tree, where the target's code is gov's, the runner itself runs such a step's witness, so gov's own
landing passes the step once its witness holds. To check a step's declaration,
gov runs it beside planted hooks and modules in a scratch copy and reads one verdict:

- `isolated` — it ran clean and touched none of your code;
- `needs-target` — it failed and touched none of your code, so it needs it: declare
  `needs-target = true`;
- `breach` — it ran your code anyway, named in the line; fix the step;
- `attended` — it already declares `needs-target = true`, and nothing ran.

To see the contract hold on this machine: <!-- usage: script:tools/govkit/upgrade_steps.py#fixture 8e855cf3 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```sh
python tools/govkit/upgrade_steps.py fixture isolation                  # exit 0
python tools/govkit/upgrade_steps.py fixture isolation --plant hook     # hook canary: absent
```

The contract is not a sandbox: a step that opens a path into your tree on purpose is not stopped,
which is what `breach` reports.

## What the receipt records about steps

The receipt, `.governance/install.json`, declares its `schema`. Schema 4 adds `steps`, one row per
step that has run on this repository: its `id`, the commit that `introduced` it (`null` for a step
that ran before its row landed), and its `state`, one of `applied`, `failed` (with the `failure`
text) or `rolled-back` (with none). An `applied` row carries a `failure` only where a rollback's
down stopped on it, and that text opens with `down interrupted:`, `down exit `, `witness still holds
after down` or `reverted check exits `. An `applied` row the walk recorded because the step's witness
already held, its up never run, carries `"via": "witness"`, set only when the receipt held no record
of the step, or a `rolled-back` one, as the walk began and no before-image of it existed; a row with
a `failed` or `applied` record, or with an image on disk, carries none, since either says an up may
have run. A `rolled-back` record says the last down completed, so any up before it was undone. The
reverse walk asks the same question before a down. A row whose up ran carries no
`via`, and `via` is legal on no other state. The last `applied` row is the last step completed.
A `failure` is absent, `null` (read as absent) or a non-empty text; any other value, `5` or `""`
say, is malformed in every state. `govkit.py check` reports a malformed `steps` field as a problem
naming the row.

A first install, by `apply` or `adopt`, is born at schema 5 with an empty `steps`. An existing
receipt at schema 4 or 5 keeps its schema and its `steps` across a re-apply, an `adopt --re-adopt` or an
`update`; one below 4 is never raised past 3 by them. An existing receipt reaches 5 only by the step
`govkit/receipt-schema-5` ([where your install came from](#where-your-install-came-from)), and
4 only by the step `govkit/receipt-schema-4`, the first row of `steps.toml`. Its up takes
a schema-3 receipt to 4 with an empty `steps` (a receipt below 3 is refused: run `update` first,
which lifts it to 3); its down takes the field out again and refuses while any other step reads
`applied`.

Below schema 4 no step row is persisted: a step's failure or interruption on such a receipt shows
only in `update`'s output and findings. The `govkit/receipt-schema-4` row itself is written once
that step's re-read of the receipt shows schema 4, like any other row. A row is recorded only on a
receipt whose `schema` is a number of 4 or more and whose `steps` is a list; anything else is
refused. `update --write` walks this step like any other; to run it by hand outside a walk: <!-- usage: script:tools/govkit/steps/receipt_schema_4.py#up 051ba178 --> <!-- usage: script:tools/govkit/steps/receipt_schema_4.py#witness f462d008 --> <!-- usage: script:tools/govkit/steps/receipt_schema_4.py#down a555ef91 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and a <repo> or <rev> placeholder -->
```sh
python tools/govkit/steps/receipt_schema_4.py up <repo>       # schema 3 -> 4
python tools/govkit/steps/receipt_schema_4.py witness <repo>  # exit 0 at schema 4
python tools/govkit/steps/receipt_schema_4.py down <repo>     # schema 4 -> 3
```

## Where your install came from

From schema 5 on, the receipt says which gov your files came from, so you can tell without asking anyone. An older
receipt held only a path on the disk of whoever ran the install, `gov_source`, and that path is gone from it.

| Field | What it holds |
|---|---|
| `release` | the [release](releases.md) you installed, such as `gov/v2026-10-30.1`, or `null` |
| `install_from` | `release-tag` where that release was found, `any-commit` where the commit had none, `source` in gov's own repository |
| `source_remote` | the address of gov's repository, `https`, `ssh` or `git@host:path`, any user name and password taken out, or `null` |
| `superseded` | each kit your receipt claimed that a successor took over, as its `id` and its `successor` |
| `deprecations` | each command or file your install still has under a name gov has moved, as `id`, `from` and `to` |
| `prior_commit` | the gov commit your last `update` moved you from, or `null` |
| `python_floor` | the oldest Python this gov supports |

An address that is a path, or no remote at all, is recorded as `null`, and the run prints `source_remote — not recorded · <why>`.
So is an address that still holds a password after its own is taken out, one inside a second address for example,
and one where the end of the password cannot be told: a raw `/` in it, or the form `user:secret@host:path`.
If you see that line, the person who installs should clone gov from an address you can reach too, with no password in it.

**Which gov you may be given.** The policy key `install.from`, in your `.governance/policy.toml`, decides. Under `release-tag`, the
default, `apply`, `adopt` and `update` take a release alone. Any other commit is refused, exit 2, before
anything is written, and the message names the newest release and what to change. For `update` and `adopt` the commit is the one
`--to` names, or with no `--to` the one the gov checkout stands at, so name a release with `--to` or check it out there. `apply`
installs what the gov checkout stands at, so check the release out. A preview, `update` or `adopt` without `--write`,
is refused as `--write` would be, so it never shows you a move you cannot make. Commit this to take any commit:

```toml
install.from = "any-commit"
```

Gov cuts its first release some time after this key exists. Until then there is nothing to hold you to, so either value installs, the
receipt reads `any-commit`, and the run prints `install.from — no release cut yet`. The first `update` after that release is
the first one that can be refused. A gov checkout cloned without tags holds no release either, so it asks its remote. Where the remote
has one, the command is refused and names the `git fetch` to run; where the remote does not answer, a line says that nobody checked.

A rollback is held to the key too, except to a commit this install ran: the receipt's `prior_commit`, or its own `gov_commit` after an
`update` that stopped partway. So you can always take your last update back, whatever it replaced. To go further back,
name a release, or commit `any-commit` first.

The environment variable `GOVKIT_INSTALL_FROM` is for a test harness, not for you. A suite that installs gov into scratch repositories
installs whatever commit it is testing, so it sets the variable to `any-commit` for the runs it starts, and the variable wins over the policy key.
Each run that uses it prints `install.from — any-commit by GOVKIT_INSTALL_FROM`, and a value the key does not allow is refused, exit 2.
In your own repository commit the policy key instead: it holds for everyone who installs, and a variable holds for one shell.

**Check it.** `python <prefix>/run-gates/check-receipt.py`, which your own gate runs, prints one `receipt source:` line. It fails when <!-- usage: script:tools/run-gates/check-receipt.py 99e4a4a5 -->
the fields cannot all be true: a `release-tag` receipt that names no release, or an address that is a path or holds a password,
a token or a user name, though an ssh address keeps its user. Under schema 5
it says that nothing was graded. It does not ask whether the release exists.

**The step.** `govkit/receipt-schema-5` takes a schema-4 receipt to 5 in the next `update --write`, and a rollback past it puts schema 4 and
`gov_source` back. `gov_source` then names the gov checkout that ran the rollback, which may not be the one that installed you. The step
writes no before-image, and its down refuses while a later step reads `applied`.

## What `update` does with steps

`govkit.py update --target <repo> --write` walks the steps after it lands the files and before it
re-renders, so a step meets the new files and the renders meet the moved ones:

- **The order.** Every step row in `--to`'s tree your repository owes, in the order `list` prints, minus
  each step the receipt's `steps` records `applied`. A step landed after `--to` is not walked.
- **A step for a kit you do not have.** A kit's step is owed only where your receipt claims that kit, and a row
  with `needs-kit = "<kit>"` only where it claims `<kit>` as well. A kit the same run installs for the first
  time counts as claimed, and a kit you dropped does not, whatever its step last recorded. A `steps.toml` step
  with no `needs-kit` belongs to no kit and is always owed. Where a kit is missing, the walk leaves the step
  out: it is in no count, no `would walk` line and no record, and one line names every step left out:
  `govkit update — steps: <n> do not apply, a kit of theirs not claimed here · <id>, <id>`. Install the
  kit later and the next `update --write` walks the step. A receipt with no `kits` list owes every step, and so
  does gov's own tree. The value is the id of an entry in `tools/govkit/registry.toml`; any other value is
  refused when the row is read. The key says where a step is owed and not what it does, so it is not frozen and a
  landed row may gain it.
- **The skip.** Each step's witness runs first. Where it holds, the step is recorded `applied` and
  its up never runs: `step <id> · skipped (witness holds)`. It carries `"via": "witness"` only where
  the receipt held no record of it, or a `rolled-back` one, and no before-image of it exists, so a
  walk killed after an up wrote leaves a re-run that records the row with no `via`, and a step
  rolled back and walked again keeps its mark. Where a step's before-image does not parse and its
  witness holds, the walk stops with exit 1 naming the image: put back its committed copy, or
  where none is committed, remove it, then run again.
- **A step that runs** is recorded `failed`, `interrupted: started <utc>, no exit recorded`, before
  its up starts, and `applied` once the up exits 0 and the witness holds. Its writes and its
  before-image under `.governance/steps/` are staged, never committed. The image is written
  whole or not at all. An image cut short by an older writer counts as absent when none of the
  paths it lists changed after it, and is written again. Where one did change, the up stops with
  exit 1 and names the image: its before bytes are gone, so put those paths back by hand and
  remove the image. A path a before-image lists inside your repository's git directory, `.git` in
  any case or wherever `git rev-parse --absolute-git-dir` points, is refused, so no up or down
  writes there. A run after a kill stages the writes and the before-image a killed step
  left unstaged, and a rollback run again after a kill stages what the killed down restored.
- **A stopped walk.** An up that exits non-zero (`exit <rc>: <its last stderr line>`, or a line
  saying it wrote nothing on stderr and giving its last stdout line), or a witness
  that still fails after it (`witness does not hold after up`), stops the walk. The steps before it
  stay applied, no down runs, the run exits 1, and the receipt's `gov_commit` does not move.
- **An attended step** (`needs-target = true`) stops the walk before its up, recorded `failed` with
  `attended: the step needs the target's code`, and writes
  `.governance/outbox/update-attended-step-<slug>.md`, naming the step, the command to run and what the
  step's own check said. Run it yourself, or let [`attend`](install.md#run-what-was-left) run it from your
  terminal; the next `update --write` skips the step once its witness holds. A step whose command only prints what to do exits 3, and
  `attend` prints it and stops there, `attended`, with nothing failed.
- **Read-only, and `--kits`.** Without `--write`, `update` prints `would walk <id>`
  for each pending step a write run would walk and runs none of them, witnesses included. A
  `--kits` run walks none and prints `steps: not walked` with the pending count; the next run without `--kits` walks them. A write run that
  already has a finding walks none either, and prints `steps: not walked — this run already has
  <n> finding(s) · <n> pending` in place of the count line.
  A receipt below schema 3 is not walked either: the run prints `steps: not walked`, a clean run
  lifts the receipt to 3, and the next `update --write` walks from there.
  A read-only run over such a receipt with no finding prints the same `steps: not walked` line, and
  no `would walk`. A read-only run does not weigh its own findings, so with a finding it still lists
  the steps a clean write run would walk.

Every write run prints one line with every count, zeros included:
`govkit update — steps: <n> pending · <a> applied · <s> skipped · stopped at <id|none>`.

**After a kill.** A killed run leaves its write lock, `.governance/outbox/.update.lock`, which names
the holder's pid and host. The next writing run on that host reclaims it by itself once the pid is
gone from the process table, or names a process started after the lock, and prints `reclaimed`. A
lock from another host, one it cannot read, or one it cannot judge because the process census cannot
run is not reclaimed: the refusal names the holder, and you delete the lock by hand once you know
that run has ended. The lock also records the platform it was taken on and, on Linux, the kernel's
boot id; a lock from another platform is not reclaimed either, so a WSL run and a Windows run on one
tree, which share a host name, never take each other's live lock. A lock from this host and platform
whose boot id differs from this kernel's is reclaimed, because the reboot ended its holder; where one
of the two boot ids is missing it is not. Two kernels that share a host name and a tree are judged
one host, so give each its own host name. On Linux it records the
pid namespace too, `pid_ns`, because two WSL distros, or a distro and a Docker Desktop container,
share one kernel boot id; a lock from another pid namespace is not reclaimed, and neither is a lock
with no `pid_ns` judged on Linux, which a govkit older than this one leaves. A lock carrying the
boot clock's start reading is judged against a running pid's boot-clock age; where either boot
reading is missing, a pid that may have been reused is not reclaimed either. Before each index write a run appends the path and the blob it stages to
`.governance/outbox/.update.lock.staged`; the run that reclaims the lock reads that journal, so the
paths the killed run staged are not refused as dirty, while a different blob you staged at one of
them still is. The step the kill interrupted reads `failed` with its `interrupted:` text, and the
next walk runs it again, or runs the row's `resume` command where it declares one. A writing `update`
records the files its file pass moved in the receipt before its first step, with `gov_commit` left
unmoved, so `update --rollback --to <that gov_commit> --write` from a killed run's state returns
those files to the bytes they had. A kit the run held back, because it refused a row of it, is
put back before the first step, so a kill leaves that kit at the bytes it had before the run.

To see it on this machine:

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```sh
python tools/govkit/upgrade_steps.py fixture walk                       # s1 to s4 applied, in order
python tools/govkit/upgrade_steps.py fixture walk --plant kill-step     # killed, re-run, converges
python tools/govkit/upgrade_steps.py fixture lock --plant lock-dead     # reclaimed
python tools/govkit/upgrade_steps.py fixture update --plant kill-walk   # update killed mid-step
```

## Rolling back

`update` refuses a `--to` older than the commit the receipt records: a downgrade is not an update.
When you do mean to go back, ask for it by name. A step's down may name that `--to` commit as
`{to}`, which resolves in a rollback's down and nowhere else; a row spelling `{to}` in any other
argv is refused when it is read: <!-- usage: verb:govkit.py:update 51bc0066 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and a <repo> or <rev> placeholder -->
```sh
python tools/govkit/govkit.py update --target <repo> --rollback --to <rev>          # preview
python tools/govkit/govkit.py update --target <repo> --rollback --to <rev> --write  # perform
```

- **When.** `<rev>` must be an ancestor of the receipt's `gov_commit`. A receipt with no
  `gov_commit`, a `<rev>` that is not an ancestor, `--rollback` with `--kits`, and a `<rev>` equal to
  the receipt's commit with no step to undo are each refused, naming why. So is a `<rev>` that `install.from` does not
  allow, unless this install ran it: see [where your install came from](#where-your-install-came-from). Without `--to`,
  `--rollback` does nothing. A receipt recording a step id a `[[retired]]` row names is refused
  only where that step was introduced after `<rev>`, since its down is owed and no row declares one.
- **A retired counted pin's step.** Three steps were retired to `-2` successors:
  `memory-tree/row-duplicate-pin-to-ledger`, `memory-tree/record-unbound-pin-to-ledger` and
  `codebase-map/dossier-decisions-empty-pin-to-ledger`. Say your receipt records one of them
  `applied` and `<rev>` is older than the commit that introduced that step. The rollback is then
  refused before any down, with exit 2 and nothing rolled back:
  `... its down is owed and no row declares one; nothing was rolled back`. No live row declares the
  predecessor's down, and the `-2` down does not stand in for it, since a `-2` down restores only
  what a `-2` up wrote, from `.governance/steps/<entry>/<pin>-pin-to-ledger-2.before.json`. The
  remedy is a `--to` at or after the commit that introduced the retired step. That rollback passes
  for this step, and the `-2` row's down there leaves the predecessor's work in place, as that
  commit's tree expects. A rollback further back stays refused, and your working tree never moves.
- **The retired kickoff-facts step.** `kickoff-manifest/facts-to-overlay` was retired to
  `kickoff-manifest/facts-to-overlay-2` in the same way. Where your receipt records the old step `applied` or
  `failed`, a rollback to a commit older than the one that introduced it is refused with the same words,
  and nothing is rolled back. The remedy is a `--to` at or after that commit. The `-2` down there restores
  only what a `-2` up wrote, from `.governance/steps/kickoff-manifest/facts-to-overlay-2.before.json`, so facts
  the old step moved stay in the overlay with every edit you made to them. That holds too after a walk
  that stopped at the `-2` step and passed once you deleted a bullet. The rollback stops at the step, with
  `down exit 1` naming that before-image, where the receipt records the `-2` step `applied` with no `via`, neither
  step's image is there, and §B still carries the bullet naming where the facts went. Two histories leave that, and
  the line names a way out of each. Where a `-2` up ran and its image is lost, restore the image or undo the up's
  writes by hand. Where a walk stopped at the `-2` step, wrote nothing and passed later, remove that step's row from
  `steps` in `.governance/install.json`; the down then leaves the facts where they are. Then run the rollback again.
  Where the receipt records the `-2` step `failed`, or the old step's image is still there, a lost `-2` image is not
  noticed: the down restores nothing and passes.
- **What runs, in what order.** Every step introduced after `<rev>` that the receipt records
  `applied` or `failed`, or records nowhere, runs its `down`, newest first, so
  `govkit/receipt-schema-4` comes last. A step that needs a kit the receipt does not claim
  is left out unless the receipt records it `applied`, so a `failed` record of a step no up ever ran
  does not stop the rollback; the record stays. A step recorded nowhere runs its witness first and is
  skipped where the witness does not hold: `step <id> · skipped (nothing applied)`. A step the
  receipt already records `rolled-back` when the run starts is not downed again. A step that runs its down is marked `down interrupted: started <utc>, no exit recorded` before it
  starts, where the receipt holds `steps`, and reads `rolled-back` once the down exits 0 and is judged to have taken effect; what
  the down restored is staged. All of this happens before any file moves; then the files return to
  `<rev>`'s bytes as any `update --to <rev>` moves them, and the receipt's `gov_commit` is set to
  `<rev>`, its `schema` left as the downs left it. Without `--write` it prints `would roll back
  <id>` for each step and runs none.
- **How a down is judged.** By default, by the step's witness: it must no longer hold after the
  down. A step with no before-image (`.governance/steps/<entry>/<slug>.before.json`) when its down
  starts that the receipt records `applied` with `"via": "witness"`, or records nowhere, wrote
  nothing to undo, so its down's exit 0 is the verdict instead. A missing before-image does not
  mean the step never ran when its up did run: an image lost after the up (an index discarded
  before the commit, say) leaves that step judged by its witness, and where the witness still holds
  the rollback stops at it with `witness still holds after down; before-image <path> absent`,
  naming the image. Restore the image, or undo the up's writes by hand, then run the rollback
  again. A row whose witness reads something no down
  changes, such as the node's own interpreter, declares `reverted = "down-exit"`, so its down's exit
  0 decides even where an image exists; `lib/python-floor-3.15` does, and so does
  `kickoff-manifest/facts-to-overlay-2`, whose down makes the lost-image check itself. A row may instead declare
  `reverted` as a command, under the same rules as `up`, `down` and `witness`, whose exit 0 means
  the down took effect. A landed row's `reverted` is frozen, like its `down`.
- **A stopped rollback.** A down that exits non-zero (`down exit <rc>: <its last stderr line>`, or
  a line saying it wrote nothing on stderr and giving its last stdout line), a
  witness that still holds after it (`witness still holds after down`), or a `reverted` command that
  exits non-zero (`reverted check exits <rc>`), stops the rollback with that step's state kept: no
  file moves, `gov_commit` does not move, and the run exits 1. Fix the cause and run the same
  command again; it resumes at that step.
- **A down only you can run.** A step with `needs-target = true` stops the rollback too, and the order names its down.
  The receipt then says `down held:` on that step. Run the command, then run the rollback again: it asks the step's
  own check, records the step `rolled-back` where that says it is undone, and goes on. Where the down was not run, it
  stops at the same step. A step that declares `reverted = "down-exit"` has no check that can tell, so let
  [`attend`](install.md#run-what-was-left) run its down, which records it. A step that an update stopped at and nobody ran
  holds nothing up: the rollback asks its check and goes past it.
- **A before-image path outside the repository.** A path a before-image lists, or the image's own
  path, is refused where it climbs out (`..`, or a backslash climb such as `..\x`),
  holds a `..` segment even one that stays inside, is rooted, UNC or on a drive, holds a colon, or
  passes through a symlink, a junction or any other reparse point.
  The refusal names the path, and for a link the segment that is linked, before anything is read
  or written; a down restores nothing, and an up writes no image.
- **After a kill past the schema step.** A rollback killed after `govkit/receipt-schema-4`'s down
  leaves the receipt at schema 3 with no `steps`. Run the same command again: it witness-probes
  every step, runs the down again of each whose witness still holds, records nothing, since the
  receipt has no `steps`, and moves the files and the stamp. Its record names the schema step
  `skipped (nothing applied)`.
- **A failed `update` never rolls back by itself.** A stopped walk leaves the steps before it
  applied and runs no down; only `update --rollback` runs downs.
- **The record.** A `--write` rollback writes `.governance/outbox/update-reverted-<from8>-<to8>.md`
  before its first down, naming both commits and the start, and finishes it before it returns: each
  step's verdict, the file counts, and whether `gov_commit` moved. A rollback killed partway leaves
  the record of what it began, `not finished`.
- **Files gov added after `<rev>`** read as withdrawals, as for any `update`: reported, with an order
  under `.governance/outbox/`, and deleted only under `--write-withdrawals`. A kit the receipt
  gained after `<rev>` stays claimed.
- **Roles.** Each file is graded under the role `<rev>`'s descriptor gives it, not the one your gov
  checkout's working tree gives it, so a file recorded `retired-edited` that `<rev>` still ships
  returns to that role. A kit whose descriptor `<rev>` does not hold keeps the working tree's.

To see it on this machine:

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```sh
python tools/govkit/upgrade_steps.py fixture rollback                         # s4 to s1 rolled back
python tools/govkit/upgrade_steps.py fixture rollback --plant down-fails      # stops at s3, resumes
python tools/govkit/upgrade_steps.py fixture rollback --plant witness-only    # no image: judged by the down
python tools/govkit/upgrade_steps.py fixture rollback --plant node-witness    # reverted = "down-exit"
python tools/govkit/upgrade_steps.py fixture rollback-update                  # update --rollback --to A
python tools/govkit/upgrade_steps.py fixture rollback-update --plant schema-step-kill-shipped-rows  # killed past the schema step, resumes
```

## What `update` does with a retired kit

`govkit.py update --target <repo>` reads the target's receipt. A claimed kit that is still a registry
entry is updated as always. One that is not, and has a `[[retired]]` row:

- **with a successor:** prints `retired <old>: claimed by its successor <new>`, classifies the kit's
  files under the successor's descriptor, and with `--write` the receipt claims `<new>` instead of
  `<old>`;
- **with `none`:** prints `retired <old>: released`, and each of its files reads `withdrawn`: with
  `--write` an order lands under `.governance/outbox/`, and nothing is deleted unless you also pass
  `--write-withdrawals`.

A claimed kit with no `[[retired]]` row still stops the whole run, naming the kit, before anything is
written. `govkit.py check` prints `<old>: retired, successor <new>` for a retired claim and counts no
problem for it.

## Where `.agent-cap.conf`'s value lives

The agent limit is the policy key `runtime.agents-in-flight` in `.governance/policy.toml`
([the agent limit](agent-limit.md)). A `FANOUT_CAP=<n>` line in `.agent-cap.conf` only lowers it.
The step `agent-cap/fanout-cap-to-agents-in-flight` moves the line out: its up writes `<n>` into the
key when the line lowers it (and leaves the policy file alone when it does not), then takes every
`FANOUT_CAP` line out of the file. Other lines are kept. Its up removes the file when only blank
lines and comments are left. The limit reads the same before and after. Its down puts both files
back byte-for-byte.
`update --write` runs it as one of its steps; to run it by hand, from this checkout, against a
repository whose `.agent-cap.conf` and policy file are committed: <!-- usage: script:tools/govkit/steps/fanout_cap.py#up 4f94983b --> <!-- usage: script:tools/govkit/steps/fanout_cap.py#witness 052d667f --> <!-- usage: script:tools/govkit/steps/fanout_cap.py#down 3f5f9500 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and a <repo> or <rev> placeholder -->
```sh
python tools/govkit/steps/fanout_cap.py up <repo>       # exit 1, writing nothing, on a bad value
python tools/govkit/steps/fanout_cap.py witness <repo>  # exit 0 once no FANOUT_CAP is left
python tools/govkit/steps/fanout_cap.py down <repo>     # exit 1 if a file changed since the up
```

Then commit the result, `.governance/steps/agent-cap/` included: the before-image there is what the
down restores from.

## Where `.unattended.conf`'s review round bound lives

A spec audit's round bound is the policy keys of [the review bounds](loop.md#how-many-rounds-a-review-takes)
now, and the driver reads no `REVIEW_ROUNDS` line. The step `unattended/review-rounds-to-policy` moves
the line out once your policy file reads the same bound. It never writes your policy file. A value of
1, or none, is the default one round and needs no key. A value N above 1 needs
`review.design.rounds = "fixed-count"` and `review.design.round-count = N`, and
`review.max-rounds = N` too where N is above 3, since a count above the ceiling is refused. For each
of those keys your policy file does not set, the up prints a `policy_edit.py set <key> <value>` line
for you to run; for each it sets to another value, a `conflict · <key> · policy <value> · conf
<value>` line for you to settle. Either way it exits 1 and writes nothing. Once every key reads its
value, the up takes every `REVIEW_ROUNDS` line out of `.unattended.conf` and keeps the file. It also
exits 1, writing nothing, on a value that is not a whole number of at least 1, or where either file
differs from your last commit. Its down puts the conf back byte-for-byte.
`update --write` runs it as one of its steps; to run it by hand, from this checkout, against a
repository whose `.unattended.conf` and policy file are committed: <!-- usage: script:tools/govkit/steps/review_rounds.py#up 902dec5b --> <!-- usage: script:tools/govkit/steps/review_rounds.py#witness aca0ad2d --> <!-- usage: script:tools/govkit/steps/review_rounds.py#down ae113c46 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and a <repo> placeholder -->
```sh
python tools/govkit/steps/review_rounds.py up <repo>       # exit 1, writing nothing, on a bad value or an unset key
python tools/govkit/steps/review_rounds.py witness <repo>  # exit 0 once no REVIEW_ROUNDS is left
python tools/govkit/steps/review_rounds.py down <repo>     # exit 1 if a file changed since the up
```

Then commit the result, `.governance/steps/unattended/` included.

## Your backlog, from one file a family to one a build

The kits now keep each build's open work in that build's own `BACKLOG.md`, where they kept one file for each id family. The step
`memory-tree/backlog-shards-to-builds` asks you to move. An update cannot do it for you: two of its answers are records that you
sign. So the first `update --write` on a repository that has not moved stops here, ends on `outcome: attended`, and leaves an order
with the commands. Every later step waits behind it.

From the root of your repository: <!-- usage: script:tools/govkit/steps/backlog_shards_to_builds.py#up d9e1bc13 --> <!-- usage: script:tools/govkit/steps/backlog_shards_to_builds.py#witness abc1e020 --> <!-- usage: script:tools/govkit/steps/backlog_shards_to_builds.py#down bf1003aa --> <!-- usage: script:tools/memory-tree/migrate_backlog.py 411263d0 -->

1. Plan it. This writes the records to sign into a build's folder:
   `python <prefix>/memory-tree/migrate_backlog.py --plan --record <folder> --record-as <unit id>`.
2. Read them, sign the same-id verdicts and the triage verdicts, and save each as a file.
3. Make the move: `python <prefix>/memory-tree/migrate_backlog.py --write --as <slug> --signed same-id=<path> --signed triage=<path>`.
   Add `--dry-run` to see what it would write.
4. Commit it, then run the update again. The step reads `BACKLOG_MODE="builds"` in `.memory-tree.conf` and passes.

A blank `BACKLOG_MODE` means `shards`, so a repository you have just installed into stops here too, at its first update.

There is no way back but git: the step's down names the commit to revert.

## Where `ROUTED_COMMIT_WAIVED` went

The key listed landed commits that the `routed commits name a specced unit` leg excused. That leg blocks only on
commits that have not landed now, and a landed one is [filed once](commit-checks.md#a-commit-that-landed-anyway), so
nothing reads the key. The step `memory-tree/routed-commit-waivers-retired` takes every assignment of it out of
`.memory-tree.conf` and keeps each other line, your comments included. A conf that is not UTF-8 is refused, exit 1,
with nothing written. Its down puts the conf back byte-for-byte. `update --write` runs it as one of its steps; to
run it by hand, from this checkout: <!-- usage: script:tools/govkit/steps/routed_waivers.py#up 5678133e --> <!-- usage: script:tools/govkit/steps/routed_waivers.py#witness 13dbd000 --> <!-- usage: script:tools/govkit/steps/routed_waivers.py#down a818c2c2 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and a <repo> placeholder -->
```sh
python tools/govkit/steps/routed_waivers.py up <repo>       # exit 1, writing nothing, on a conf that is not UTF-8
python tools/govkit/steps/routed_waivers.py witness <repo>  # exit 0 once no ROUTED_COMMIT_WAIVED is left
python tools/govkit/steps/routed_waivers.py down <repo>     # exit 1 if the conf changed since the up
```

Then commit the result, `.governance/steps/memory-tree/` included, and add this line to `.gitattributes`, so that two
branches that both moved the file's mark merge with no conflict:

```gitattributes
memory/project/routed-debt.txt merge=ours
```

The step does not write the file. Your next `regen.py --write` does, by your own rules, and a landing runs it. In a
repository with a long history the first write can outlive `GATE_REGEN_BOUND`; run the kit's own command there once
and commit the file:

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```sh
python <prefix>/memory-tree/routed_commits.py --debt-write
```

## Where `INHERITED_RED`'s value lives

Which red blocks a landing is the policy key `verdict.blocks` in `.governance/policy.toml` now, and
neither the pre-push hook nor the driver reads an `INHERITED_RED` line. Before, each read it from
its own file: the hook from `.githooks/gate-env.sh`, and the driver from the file `GATE_POLICY_FILE`
names in `.unattended.conf`, or from `.githooks/gate-env.sh` too where that key is blank or absent
or there is no conf. The step `govkit/inherited-red-to-verdict-blocks` reads both files, each only
where present, and writes the value they meant.

It reads each file as the hook and the driver read it: the value is the one on the last line that
begins exactly `INHERITED_RED=`, a trailing ` # comment` and one pair of quotes taken off. A line in
any other spelling, such as `export INHERITED_RED=park`, an indented line, a commented one, or
`INHERITED_RED = land` with spaces around the `=`, is not an assignment, because neither reader
read it. A last `INHERITED_RED=` with nothing after it means no value, whatever an earlier line said.
The value it reads becomes:

| What the files hold | What `[verdict] blocks` gets |
|---|---|
| `land` | `own-mixed-contended` |
| `park` | `every-red` |
| any other value, `Park` and `LAND` included | `every-red`, as both readers read it |
| a `GATE_POLICY_FILE` that is absolute or climbs out of the tree, beside a key in `.githooks/gate-env.sh` | `every-red`, as the driver read it; that file is neither read nor edited |
| a blank value, or no `INHERITED_RED` in either file | nothing: the catalogue default `own-only` applies |

Where the two files say different things, the step writes the one that blocks more, `every-red`.
Where your policy file already sets `verdict.blocks` to another value, the up prints `conflict ·
verdict.blocks · policy <value> · gate <value>`, exits 1 and writes nothing, so you settle which
one decides and run it again. It also exits 1, writing nothing, on a file that is not UTF-8. The up
then takes those `INHERITED_RED=` assignments out of each file, leaves every other line as it was,
and keeps the file. Its witness prints one line per file it reads, naming the file, the value found
and the value written, and holds once neither file assigns the key. A line that spells the key in
another way stays where it is, and the witness names it as `not an assignment <file>:<line>`
without failing, so you can delete or fix it by hand. Its down puts every file back byte-for-byte.
`update --write` runs it as one of its steps; to run it by hand, from this checkout: <!-- usage: script:tools/govkit/steps/inherited_red.py#up 7d308cd4 --> <!-- usage: script:tools/govkit/steps/inherited_red.py#witness 79b2b797 --> <!-- usage: script:tools/govkit/steps/inherited_red.py#down 14a9242d -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and a <repo> placeholder -->
```sh
python tools/govkit/steps/inherited_red.py up <repo>       # exit 1, writing nothing, on a conflict
python tools/govkit/steps/inherited_red.py witness <repo>  # exit 0 once no INHERITED_RED is left
python tools/govkit/steps/inherited_red.py down <repo>     # exit 1 if a file changed since the up
```

Then commit the result, `.governance/steps/govkit/` included.

## What this release's steps do to your repository

Eight moves reach an installed repository through `update`, each named here with what it leaves
behind.

- **Your receipt says where it came from.** The step `govkit/receipt-schema-5` puts the release, gov's address and five more fields into
  `.governance/install.json`, in place of `gov_source`. See [where your install came from](#where-your-install-came-from). Commit the
  receipt. If you read `gov_source` anywhere, read `gov_commit` or `source_remote` instead.

- **Your kickoff manifest's facts move into the overlay.** The step
  `kickoff-manifest/facts-to-overlay-2`, the successor the `[[retired]]` row of
  `kickoff-manifest/facts-to-overlay` names, reads the manifest at your `manifest_path` answer and turns
  each top-level `- ` bullet of its `## §B` section, the bullets above the first `###` sub-head, into
  one level-2 unit of `.governance/instructions.toml`, tagged `repo.kickoff.f<NN>` by the bullet's
  position and scoped to the orientation card, which prints them under `## pockets`
  ([the orientation card](orientation-card.md)). §B then opens with one bullet naming where the facts
  went and the write command, `instructions_edit.py`, at the path your install holds it. A bullet the
  statement grammar or the overlay reader refuses, such as the template's placeholder bullets that
  carry no value, stays in §B as guide text, and the up names each one by position and why, and still
  exits 0. With no `manifest_path` answer, no manifest at it, no `## §B` heading or no playbook kit's
  write command in your tree, there is nothing to move and nothing is written. Its witness holds once
  §B carries that bullet and only bullets the up would keep. It judges no fact, so one you reword, add
  or remove in the overlay later still reads applied. Its down puts the manifest and the
  overlay back byte-for-byte. Commit the result, `.governance/steps/kickoff-manifest/` included, and
  regenerate the policy mirror, since the overlay changed.

  Where the old step already ran, `update` records the successor `applied` through its witness and writes
  nothing. Where the old step's up was killed before it wrote the manifest, the successor's up puts the overlay
  back as that up found it, removes the old before-image and makes the move afresh. It does that only where
  the overlay is as the old up found it or as it left it. Where the kill cut the overlay short, or you edited
  it since, the up refuses instead, as below. Where the old up was killed after the manifest, the successor
  reads applied, and you commit what the old up left in your tree. Where you added a bullet to §B after the
  old step ran, the successor reads not applied and `update` moves that bullet, or stops with `already holds`
  where a unit has the tag of the bullet's position. The remedy is to add the fact with the write command,
  delete the bullet and run `update` again. Add every later fact with the write command too, never as a bullet of §B.

  The successor's up stops with exit 1 and writes nothing where going on could lose what a file now holds: a file its
  before-image, or a killed old up's, lists is neither as that up found it nor as it left it, or your `manifest_path`
  answer names another manifest than the image does. The line names what differs and the image, and does not say
  whether that up finished. Its one remedy keeps your facts either way:

  1. Compare each named file with git and with its `before` in the image, under `paths`. That value is base64 of what
     the file held when that up started, edits you had not committed included, and `null` where there was no file.
     Put back what is missing that you did not remove, take out a row cut short, keep your own edits, and leave a
     renamed file where it is.
  2. Run `update` again.
  3. Where it still stops there, take each bullet left in §B but the one saying where the facts went. Add it with the
     write command under a free tag unless the overlay holds its fact, then delete it, or leave it where that command
     refuses its text.
  4. Where a bullet stays in §B and none says where the facts went, put the line the refusal prints for that in front
     of it. A bullet left there without that line reads not applied, however often you run `update`.
  5. Run `update` once more.

  Leave the before-image where it is. A manifest that the old step's killed up cut short is not noticed, and one cut
  short by either up can read applied, so after any kill read `git diff` of the manifest before you commit.

- **Your adopter rules move into the overlay.** The step `playbook/adopter-rules-to-overlay-2`, the
  successor the `[[retired]]` row of `playbook/adopter-rules-to-overlay` names, turns
  each `- ` line of `[charter] adopter_rules` in `.governance/deploy.toml` into one level-0 unit of
  `.governance/instructions.toml`, tagged `repo.rule-<NN>-<words>` in the rules' order and scoped to
  every reader, then takes the key out of `deploy.toml`, every other byte kept. The rendered charter
  holds the same rules in the same order before and after. The up refuses, writing nothing, on a key
  line that is not a `- ` line, a rule the overlay reader refuses, a rule over the one-line budget,
  or an overlay already holding a level-0 unit whose tag sorts below the converted rules. Its witness
  holds once the key is gone and each rule is a level-0 unit's text or carries the rule's tag, so a
  rule you edit after the up still reads applied; its down puts both files back
  byte-for-byte. The key stays a key the render reads, so a repository that has not run the step
  renders as before.
- **The seeded charter template is retired.** The `playbook` entry no longer copies the template to
  the path your `playbook_path` answer named: the `playbook-render` kit ships the template beside its
  engine, and the `[[retired]]` row `playbook/seeded-template` names the old copy. `update` keeps
  your copy either way: an edited one reads `retired-edited` and gets one order under
  `.governance/outbox/` (none under `install.retired-edits = keep`), and one you never edited reads
  `withdrawn`, deleted only under `--write-withdrawals`.
- **The agent-instructions kit is retired into `playbook-render`.** Its wiring is the renderer's
  `entry-files` scope. A receipt claiming `agent-instructions` is carried to `playbook-render`, as
  above, and your `CLAUDE.md` import line is left as it is. Where your `deploy.toml` `kits` (or a
  `--kits` list) still names `agent-instructions`, `plan`, `apply`, `adopt` and `intake` read it as
  its successor `playbook-render`, and an id a `[[retired]]` row retires with `none` is dropped from
  the list; an id that is neither an entry nor retired is still refused. Gov's
  own bar runs the renderer's `--check-render --scope entry-files` as the `playbook-render` line of its
  `kit wiring (every descriptor's check)` leg, where the leg `agent-instructions wiring` ran it before; an adopter that held the agent-instructions kit stops
  carrying it at its next `update`, and runs that command itself to check its entry files.
- **`playbook-render` joins the default selection**, because the `check-microformats` gate now grades
  the template it ships. `update` installs it as a default-gained kit, and the receipt claims it
  from then on. An existing adopter's next `update` adds the `policy` kit too, because it joined the
  default selection and `playbook-render` requires it.
- **The `loop` kit joins the default selection**, because the `roles` kit now requires it: the roles
  kit reads each workflow's order from the loop definition the `loop` kit ships. `update` installs
  it as a default-gained kit, and the receipt claims it from then on. A `--kits`-scoped `update`
  gains nothing, and a `--kits` selection naming `roles` names `loop` too or is refused. An `update`
  over a receipt claiming `roles` without `loop` that is `--kits`-scoped, or that cannot work the
  gain out because the receipt records no `gov_commit` or the registry is unreadable at a vintage,
  is refused before it writes, naming why; `apply --kits roles,loop` installs both.
- **Three memory-tree steps grade your records, and one may retag them.** The step
  `memory-tree/serves-journal-read-as-log` reads every record whose `**Serves:**` kind is `journal`
  through its alias, `log`, prints how many it read and rewrites none; it stops `update` only on a
  record the alias does not reach. The step `memory-tree/readme-front-matter-graded` grades each
  build README's front matter against the declared keys and prints `<path>: <key> unknown` for a key
  outside them, and `<path>: <key> derived` for a typed derived key where its legacy population is
  armed; it writes nothing and stops `update` on any finding, so you edit the key before your next
  hygiene run refuses it. The step `memory-tree/legacy-anchors-retag` writes only where your
  committed policy sets `memory.legacy-anchors = "retag"`: each untagged `##` heading of a record
  takes its derived anchor as its authored tag, `## [<anchor>] <heading>`, specs, fenced blocks and
  generated regions untouched and every other byte kept; under `derived`, the default, or `none` it
  writes nothing. Its down puts every record back byte-for-byte. Commit the result,
  `.governance/steps/memory-tree/` included.

## How gov proves a step before you meet it

Before a step reaches your repository, gov walks it over an install of an older vintage. The
`upgrade-walk` leg builds **release-0**: a scratch clone of gov, made without tags and checked out at
the commit `tools/govkit/fixtures/release-0/pin.txt` pins, runs its own `apply` into a scratch
repository with the kits and answers of the fixture's `deploy.toml`. The adopter edits in
`plants.toml` are committed on top, and the clone then moves to today's tip, so `update` walks every
declared step over that tree the way it would over yours. Every compare reads the tree outside `.git/`
and `.governance/outbox/`, with the index, and reads the receipt's re-measured fields the way the
records that own them declare. Run it from this checkout: <!-- usage: script:tools/govkit/upgrade_walk.py 0cfca8d3 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```sh
python tools/govkit/upgrade_walk.py                           # every case, then every arm
python tools/govkit/upgrade_walk.py --list                    # the pin, the steps in walk order, the rows
python tools/govkit/upgrade_walk.py --case kill --step lib/python-floor-3.15
python tools/govkit/upgrade_walk.py --case down --inject lossy-down   # watch a case go red
```

Each case starts from a fresh copy of release-0, and each prints one line per step. `update` passes
over a step whose kits release-0 does not claim, so every case but `isolation` leaves it out, and the
leg names each one it left out on a `not graded here` line:

- `up` — every step reads `applied` in the receipt and its witness exits 0 afterwards. The
  `memory-tree/row-duplicate-pin-to-ledger-2` step's before-image and every path it lists are staged
  after the walk, none left with an unstaged change.
- `down` — after `up`, `update --rollback --to <pin> --write` leaves a tree equal to release-0. The
  paths that step's image listed in the up tree, the image among them, are staged again after the
  rollback.
- `reup` — walking up again from that rolled-back tree equals the first walk.
- `plants` — each adopter edit is carried (still there, or read back through the policy reader) or
  ordered: an order of its kind names it, the file gov writes under `.governance/outbox/` for that
  kind and path (an edited render's `render-edited`, say). An order of another kind does not count.
- `skip` — each step, passed unrun, changes the outcome: a step that changes nothing is not
  load-bearing. A step that only matters under a condition, like the Python floor under an older
  interpreter, is proven under that condition.
- `kill` — each step's up is killed after its first write, leaving a dead holder's lock; the re-run
  equals `up`, and a rollback from the killed state equals release-0. A step whose witness already
  holds on release-0 is forced into its up, and the line says `forced`.
- `fail` — each step's up fails with exit 1: the walk stops there, every earlier step `applied`, that
  one `failed`, and nothing later recorded.
- `shims` — the tagless clone has no release, so no shim reads closable, and every installed
  forwarder is still in the walked tree; with none declared it prints `shims: 0 declared`.
- `isolation` — each step's up and witness, run beside planted canaries over a scratch copy, reach
  none of your code.

After the cases, the leg injects each defective step or plant of `arms.toml` and expects its case to
go red naming its defect, the row's `needle`; one that stays green, or goes red for another reason,
is a red. Before anything else, every run checks its own graders: each check the leg grades by is
fed inputs whose answer is known, and a wrong answer is exit 1. Exit 0 is green, 1 a red, and 2 when
nothing could be measured: the pin carries a step row, release-0 does not apply clean, a plant's path
is absent at release-0, no step is declared, or a file under the leg's `govkit` or `lib` directory
differs from HEAD, outside the leg's own files: the walk runs HEAD's committed engine, so commit or
stash the edit first. The whole leg takes over an hour, so it is held: it runs on demand and in remote
CI's self-test job, never on every push.

**Gov takes every step first, and a release waits for it.** Each landing on gov runs `update` over gov's own tree, and commits what it
did to gov's own receipt, `.governance/install.json`. A release is then cut only at a commit whose tree holds a green record: the
receipt lists every step declared at that commit, and each one reads `applied`. To ask that of any commit: <!-- usage: script:tools/govkit/upgrade_steps.py#gov-first 9ea9e344 -->

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```sh
python tools/govkit/upgrade_steps.py gov-first <sha>
```

It prints one line, `gov first — <sha8> · <state> · <why>`, read from that commit and never from your working tree. It exits 0 on
`green`, 1 on the two states below, and 2 when `<sha>` names no commit or the step rows there do not read. At either of the two,
[`govkit.py cut`](releases.md#cut-a-release) prints `cut refused — <sha8> has no green gov-first record`, makes no tag and asks you.
What a commit says never changes, so cut at a later one and answer that question `decline`:

- `absent` — the commit holds no source-mode receipt that reads, or one that lists no step. It is older than gov's own walk, or the
  receipt was damaged. Cut at a later landing. If the newest one reads `absent` too, restore the receipt from the last commit that reads
  `green`, and land that.
- `red` — a step is not `applied`, is declared and not listed, or is listed and neither declared nor retired. The line names it. Such a
  commit did not come through `push-main.sh`, or its receipt was edited by hand. Run
  `python tools/govkit/govkit.py update --target . --write` in gov's checkout, repair the step it stops at, and land the receipt with
  `push-main.sh`.

It runs no witness again, and a commit that went round the lander reads `green` where its receipt still lists every step.
