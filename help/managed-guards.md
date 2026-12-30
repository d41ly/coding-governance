# Keeping the guards out of the project's reach

Some of the hooks your kits install can refuse an act: a write outside the task, a stop with work still open, one agent too many.
These are the **core guards**. They are wired in `.claude/settings.json`, a file of your project, so whoever can edit the project
can also switch them off.

On a machine you look after, you can install the same guards a second time in a place the project cannot edit: the **managed
settings** of Claude Code. The policy key `install.guards` says whether your project asks for that. <!-- usage: policy:install.guards 6c391a24 -->

| Value | Where the core guards are |
|---|---|
| `project` (the default) | in your project's settings alone |
| `managed` | in your project's settings, and also in the managed settings of each machine where an operator installed them |

```toml
[install]
guards = "managed"
```

The value is read as you landed it, never from an edit you have not landed. It installs nothing by itself. No update, hook or agent
of gov writes the managed files: you do, once on each machine.

## Install them on a machine

You need the rights of an administrator. Without them the command cannot write, and says `write failed`.

1. Land `guards = "managed"`.
2. See which file it will write. On Windows this is in `C:\Program Files\ClaudeCode`, on macOS in <!-- usage: script:tools/settings-merge.py#--resolve-target 9b4b42da -->
   `/Library/Application Support/ClaudeCode`, on Linux in `/etc/claude-code`:

   <!-- run: no — runs a kit by a path of your own install, a placeholder the shell reads as a redirect -->
   ```bash
   python <prefix>/settings-merge.py --resolve-target
   ```

3. As an administrator, from the root of your repository, install: <!-- usage: script:tools/settings-merge.py#--install-guards 0ff901ff -->

   <!-- run: no — it writes the managed settings of the machine it runs on -->
   ```bash
   python <prefix>/settings-merge.py --install-guards
   ```

It writes two files and leaves the machine's own `managed-settings.json` alone:

- `managed-settings.d/gov-guards.json`: the hook entries Claude Code reads.
- `gov-guard-packs.json`: the list of guards to run.

Run it again after an update of your kits. A run with nothing to change writes nothing. To take the guards out of the machine, delete
both files as an administrator.

## See what a machine holds

<!-- run: no — runs a kit by a path of your own install, a placeholder the shell reads as a redirect -->
```bash
python <prefix>/settings-merge.py --check-guards
```

It prints one line for each guard, and nothing under `project`. The wiring check that runs at the start of each session prints the <!-- usage: script:tools/settings-merge.py#--check-guards fbd76526 -->
same lines, and an update prints one line when something is missing.

| Word | Meaning | What to do |
|---|---|---|
| `ok` | the machine holds the guard as your repository renders it | nothing |
| `note` | the machine does not hold it. The guard still runs from your project's settings | install it, if you want it there |
| `UNWIRED` | the machine holds something else in its place, or a file that cannot be read | see the next section |

Only `UNWIRED` makes the check fail, so a fresh clone or a CI machine stays green.

## One machine, one set of kits

The managed files count for every project on the machine. That works when your repositories keep their kits in the same folder and
at the same release:

- **The kits sit in different folders.** The second repository's install is refused. It names both commands and rewrites nothing,
  because a rewrite would switch the first repository's guards off.
- **The releases differ.** The check in one repository says `UNWIRED` after an install from the other. Install again from the one
  you want to count.
- **A project has no kits.** The hook entry finds no program there, and Claude Code shows an error on each call. The call goes on.
- **A project has the program and lacks one guard.** That guard is passed over, with one line on stderr.
- **A repository you do not trust** holds a file at that same place. The hook entry names no program of its own: it runs
  `${CLAUDE_PROJECT_DIR}/<prefix>/runtime/dispatch.js`, whatever file the opened repository has there, with your rights and in every
  repository on the machine, and that program starts the guards the machine's list names, as this repository holds them. So install the
  guards on a machine only where you would run any repository's programs that you open there. Open an unknown clone under another
  account, on another machine or in a container. Claude Code 2.1.319 says that it leaves a folder's own hooks out until you trust the
  folder. That was read in its messages and not seen at work, and none of them says that a hook of the machine waits for that too.
- **`GOV_SETTINGS_JSON` is set**, because your project's settings sit outside the repository. That file is then taken for the managed
  one: the install refuses it, and the check says `note` for ever. Unset the variable for the install.
- **`GOV_SETTINGS_JSON` names a managed file.** Unset it before you install or update your kits. They read the variable as your
  project's settings, and your project's hooks must not go into a file that serves the whole machine. So the update refuses that
  file and leaves it as it is, and names each hook it did not wire. Run `apply` without the variable to wire them.
- **A guard's program is outside your repository**, through a `..` or a link. The install is refused and names the guard, because
  every other repository on the machine would run that program too. Where a machine's list holds such a guard already, it is passed
  over like one your project lacks.

## What this does not protect

- **A managed folder that you can write to.** An agent runs with your rights, so it can write there too, and nothing is protected.
  The kits do not notice this. Try to create a file in the folder as your everyday user: it must fail.
- **The hook programs.** They stay files of your project. Someone can still edit a guard, or the program that starts it, or delete the
  file, and a guard whose file is gone is passed over.
- **The environment.** Your project's settings can set variables for the hooks. `GOV_GUARD_PACKS`, which names a second list of guards
  for tests, can add one. It cannot take out a guard of the machine's list or replace it. A variable that makes `node` load other code
  first can do anything.
- **A guard list that cannot be read.** Each call then runs the project's own guards and says so on stderr, so a broken file locks
  nobody out. The check says `UNWIRED`.
- **A policy your company sends to the machine** (MDM or server-managed). Claude Code may then read that policy alone, and the files
  here count for nothing. The check cannot see it.
- **A program that cannot start.** With `runtime.hook-failure` at `closed`, your project's hook entry blocks the call when the program
  cannot start. The managed entry does not, since it also counts in projects without kits. Claude Code runs the two as one, and
  probably keeps the managed one, so on such a machine a missing program no longer blocks.

Where the folders are, and that Claude Code reads them, was read from version 2.1.319 of Claude Code. A later version could move them.
