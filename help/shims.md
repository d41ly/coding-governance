# Forwarders for a moved path

**What it is.** When gov moves a command, a hook path or a module import, the old path keeps working
for a while as a **forwarder**: a small generated file at the old path that forwards every call to
the new one. Your scripts and hooks keep running while you move them over, and the forwarder tells
you where the surface went.

Two forwarders ship today, both for a flag of a script that stays rather than for a whole path: the
memory-tree kit's `gen_build_index.py --new-build` and `gen_build_index.py --new-spec` now forward
to the record door, `gov_record.py new build-readme` and `gov_record.py new spec`. Every argument after
the flag passes through unchanged, so the call writes what the door writes and exits as the door does:
a refused call prints `refused build-readme: <why>` (or `refused spec:`) and exits 2, where the old
flag printed `build-index: <why>` and exited 1.

## What you see when you call a moved path

The call runs exactly as before: the forwarder passes every argument, your stdin and the target's
exit status through unchanged. What it adds depends on `install.on-shim-call` in your <!-- usage: policy:install.on-shim-call 28513ea3 -->
`.governance/policy.toml`:

| Value | What a call does |
|---|---|
| `warn` (the default) | prints one line on stderr naming the old path, the new path, and that the forwarder is held only until its deprecation window closes; and adds one line to the journal |
| `journal` | adds one line to the journal and prints nothing |

```toml
[install]
on-shim-call = "journal"
```

The value is read from your **committed** policy at its landed revision, never from your working
tree, so an uncommitted edit changes nothing until it lands. An unset key reads `warn`. When the
policy cannot be read (an invalid value with no valid revision behind it, or no policy kit in the
install), the forwarder reads `warn`, its stderr line adds `(the policy could not be read, so this
reads warn)`, and the call still forwards: a forwarder never blocks a call.

## Where the journal is

One JSON object per call, appended to the file `git rev-parse --git-path govkit/shim-calls.jsonl`
names in the repository the call runs in, under the git directory, so a call never dirties your
working tree:

```json
{"utc": "2026-10-23T10:00:00Z", "shim": "memory-tree/hygiene-entry", "from": "tools/memory-tree/check-old.sh", "to": "tools/memory-tree/check-memory-hygiene.sh", "mode": "warn"}
```

It records the time, the forwarder's id, both paths and the mode, and never the call's arguments, so
a secret passed on a command line stays off disk. A call outside a git work tree journals nothing and
says so on stderr.

## How long a forwarder is held

Gov keeps a forwarder until `install.deprecation-window` releases (0, 1, 2 or 4; default 2) have been <!-- usage: policy:install.deprecation-window 7a4e6868 -->
cut since the commit that landed it, and holds every forwarder while no release has been cut at all.
A release is a `gov/v<date>.<n>` tag on gov's default branch: see [Releases](releases.md). Gov's `govkit selfcheck` refuses a forwarder
marked closed before its window allows it. Move your calls to the new path before then: once the
window closes, a later release may take the forwarder away.

## For gov's own maintainers

A moved surface is one `[[shim]]` row in `tools/govkit/shims.toml`; `python tools/govkit/shims.py
--write` renders its forwarder and `--check` reds one edited by hand. `--fixture --plant
<sh|js|py|module|window|parity-edit>` builds a scratch repository and prints what a forwarder did.

A row of the `verb` kind forwards one flag of a script that stays. Its `from` is the script's path
and the flag, its `to` the target script's path and its words. Its forwarder is a block inside the
`from` script, the function `run_shim_<slug>`, written above the script's `def main(` line and called
by the script's dispatch for that flag. `--check` compares the block with its render while the row is
open, and reds a block still present once the row is closed.
